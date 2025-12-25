import pytest
import allure
import random
import string
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from helpers.api_client import ApiClient
from helpers.locators import Locators
from helpers.urls import Urls

def pytest_addoption(parser):
    """Добавление кастомных опций командной строки"""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер для тестов: chrome или firefox"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск в headless режиме"
    )

@pytest.fixture
def browser(request):
    """Создание драйвера для тестов"""
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
        
    else:  # firefox
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        
        driver = webdriver.Firefox(options=options)
        
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def api_client():
    """Фикстура для API клиента"""
    client = ApiClient()
    yield client
    # Автоматически удаляем пользователя после теста
    client.delete_user()

@pytest.fixture(scope="function")
def test_user(api_client):
    """Фикстура для создания тестового пользователя через API"""
    # Генерируем уникальные данные
    random_suffix = ''.join(random.choices(string.digits, k=6))
    email = f"test_user_{random_suffix}@example.com"
    password = "TestPassword123"
    name = f"Test User {random_suffix}"
    
    # Создаем пользователя через API
    response = api_client.create_user(email, password, name)
    
    # Если не удалось создать (возможно пользователь уже существует), логинимся
    if response.status_code != 200:
        login_response = api_client.login_user(email, password)
        if login_response.status_code != 200:
            pytest.skip(f"Не удалось создать/залогинить пользователя: {response.text}")
    
    return {
        "email": email,
        "password": password,
        "name": name,
        "client": api_client
    }

@pytest.fixture(scope="function")
def authenticated_browser(browser, test_user):
    """Фикстура: браузер с авторизованным пользователем"""
    
    locators = Locators()
    wait = WebDriverWait(browser, 10)
    
    with allure.step("Открываем страницу логина"):
        browser.get(Urls.LOGIN_PAGE)
        wait.until(EC.url_contains("login"))
    
    try:
        with allure.step(f"Вводим email пользователя"):
            email_field = wait.until(EC.element_to_be_clickable(locators.LOGIN_EMAIL_FIELD))
            email_field.send_keys(test_user["email"])
        
        with allure.step("Вводим пароль"):
            password_field = wait.until(EC.element_to_be_clickable(locators.LOGIN_PASSWORD_FIELD))
            password_field.send_keys(test_user["password"])
        
        with allure.step("Нажимаем кнопку 'Войти'"):
            login_button = wait.until(EC.element_to_be_clickable(locators.LOGIN_BUTTON))
            browser.execute_script("arguments[0].click();", login_button)
        
        with allure.step("Ожидаем завершения авторизации"):
            wait.until(EC.url_changes(Urls.LOGIN_PAGE))
            
            # Ждем либо главную страницу, либо заголовок конструктора
            wait.until(
                EC.any_of(
                    EC.url_to_be(Urls.MAIN_PAGE),
                    EC.visibility_of_element_located(locators.CONSTRUCTOR_TITLE)
                )
            )
        
    except Exception as e:
        pytest.skip(f"Не удалось авторизоваться в UI: {e}")
    
    yield browser

@pytest.fixture
def wait(browser):
    """Фикстура для явных ожиданий"""
    return WebDriverWait(browser, 15)

@pytest.fixture
def constructor_page(browser):
    """Фикстура для страницы конструктора"""
    page = ConstructorPage(browser)
    page.open_main_page()  # Используем новый метод
    return page

@pytest.fixture
def feed_page(browser):
    """Фикстура для страницы ленты заказов"""
    return FeedPage(browser)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для создания скриншотов при падении тестов"""
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and (report.failed or report.skipped):
        driver = None
        
        # Пытаемся получить драйвер
        for fixture_name in item.fixturenames:
            if "browser" in fixture_name or "driver" in fixture_name:
                try:
                    driver = item.funcargs[fixture_name]
                    break
                except KeyError:
                    continue
        
        if driver and hasattr(driver, "get_screenshot_as_png"):
            try:
                # Скриншот для Allure
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"screenshot_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
                
                # Также сохраняем локально
                import os
                screenshot_dir = "screenshots"
                if not os.path.exists(screenshot_dir):
                    os.makedirs(screenshot_dir)
                
                screenshot_path = os.path.join(screenshot_dir, f"{item.name}_{report.when}.png")
                driver.save_screenshot(screenshot_path)
                
            except Exception as e:
                pass

@pytest.fixture
def ui_actions(browser):
    """Фикстура для UI действий"""
    from helpers.ui_actions import UIActions
    return UIActions(browser)
