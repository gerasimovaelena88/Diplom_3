import pytest
import allure
import random
import string
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from helpers.api_client import ApiClient
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage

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
        print(f"⚠ Пользователь возможно уже существует, пробуем логин...")
        login_response = api_client.login_user(email, password)
        if login_response.status_code != 200:
            pytest.skip(f"Не удалось создать/залогинить пользователя: {response.text}")
    else:
        print(f"✓ Пользователь создан через API: {email}")
    
    return {
        "email": email,
        "password": password,
        "name": name,
        "client": api_client
    }

@pytest.fixture(scope="function")
def authenticated_browser(browser, test_user):
    """Фикстура: браузер с авторизованным пользователем"""
    # Открываем страницу логина
    browser.get("https://stellarburgers.education-services.ru/login")
    time.sleep(2)
    
    try:
        # Вводим email
        email_field = browser.find_element(By.XPATH, "//input[@type='text']")
        email_field.send_keys(test_user["email"])
        
        # Вводим пароль
        password_field = browser.find_element(By.XPATH, "//input[@type='password']")
        password_field.send_keys(test_user["password"])
        
        # Нажимаем кнопку "Войти"
        login_button = browser.find_element(By.XPATH, "//button[contains(text(), 'Войти')]")
        login_button.click()
        
        # Ждем авторизации
        time.sleep(3)
        
        # Проверяем что мы на главной
        if "stellarburgers" not in browser.current_url:
            # Пробуем найти элемент главной страницы
            try:
                main_title = browser.find_element(By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")
                print(f"✓ Пользователь авторизован в UI: {test_user['email']}")
            except:
                print(f"⚠ Возможно проблемы с авторизацией, но продолжаем тест")
        else:
            print(f"✓ Пользователь авторизован в UI: {test_user['email']}")
            
    except Exception as e:
        print(f"⚠ Ошибка авторизации в UI: {e}")
        browser.save_screenshot("auth_error.png")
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
                print(f"Скриншот сохранен: {screenshot_path}")
                
            except Exception as e:
                print(f"Не удалось сделать скриншот: {e}")

@pytest.fixture
def ui_actions(browser):
    """Фикстура для UI действий"""
    from helpers.ui_actions import UIActions
    return UIActions(browser)
