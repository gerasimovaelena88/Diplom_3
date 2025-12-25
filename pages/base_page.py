import allure
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from helpers.locators import Locators
from helpers.ui_actions import UIActions
from helpers.test_data import TestData
from helpers.urls import Urls

class BasePage:
    """Базовый класс для всех страниц с использованием helpers"""
    
    def __init__(self, driver):
        self.driver = driver
        self.locators = Locators()  
        self.actions = UIActions(driver)   
        self.data = TestData()       
        self.base_url = Urls.BASE_URL
    
    @allure.step("Открыть страницу: {path}")
    def open(self, path=""):
        """Открыть страницу"""
        url = f"{self.base_url}{path}"
        
        # Сохраняем текущий URL для проверки смены страницы
        current_url = self.driver.current_url
        
        # Открываем новую страницу
        self.driver.get(url)
        
        # Ждем пока URL изменится (страница начала загружаться)
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.url_changes(current_url))
        
        # Ждем пока страница полностью загрузится
        wait.until(lambda driver: driver.execute_script('return document.readyState') == 'complete')
        
        return self
    
    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=10):
        """Найти элемент с ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    @allure.step("Найти элементы: {locator}")
    def find_elements(self, locator, timeout=10):
        """Найти все элементы с ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator, timeout=10):
        """Кликнуть по элементу"""
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return self
    
    @allure.step("Проверить видимость элемента: {locator}")
    def is_element_visible(self, locator, timeout=10):
        """Проверить видимость элемента"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator, timeout=10):
        """Получить текст элемента"""
        element = self.find_element(locator, timeout)
        return element.text.strip()
    
    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def send_keys(self, locator, text, timeout=10):
        """Ввести текст в элемент"""
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.clear()
        element.send_keys(text)
        return self
    
    @allure.step("Выполнить JavaScript: {script}")
    def execute_script(self, script, *args):
        """Выполнить JavaScript"""
        return self.driver.execute_script(script, *args)
    
    @allure.step("Кликнуть через JavaScript: {locator}")
    def click_via_js(self, locator, timeout=10):
        """Кликнуть на элемент через JavaScript"""
        element = self.find_element(locator, timeout)
        self.execute_script("arguments[0].click();", element)
        return self
    
    @allure.step("Перетащить элемент из {source_locator} в {target_locator}")
    def drag_and_drop(self, source_locator, target_locator, timeout=10):
        """Выполнить Drag & Drop"""
        source = self.find_element(source_locator, timeout)
        target = self.find_element(target_locator, timeout)
        
        action_chains = ActionChains(self.driver)
        action_chains.drag_and_drop(source, target).perform()
        return self
    
    @allure.step("Нажать клавишу ESC")
    def press_escape(self):
        """Нажать клавишу ESC"""
        from selenium.webdriver.common.by import By
        body = self.driver.find_element(By.TAG_NAME, 'body')
        body.send_keys(Keys.ESCAPE)
        return self
    
    @allure.step("Получить текущий URL")
    def get_current_url(self):
        """Получить текущий URL"""
        return self.driver.current_url
    
    @allure.step("Сделать скриншот")
    def take_screenshot(self, filename="screenshot.png"):
        """Сделать скриншот"""
        self.driver.save_screenshot(filename)
        return filename
    
    @allure.step("Дождаться загрузки элемента: {locator}")
    def wait_for_element(self, locator, timeout=10):
        """Дождаться появления элемента"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    @allure.step("Дождаться кликабельности элемента: {locator}")
    def wait_for_clickable(self, locator, timeout=10):
        """Дождаться кликабельности элемента"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    @allure.step("Проверить что элемент содержит текст: {text}")
    def element_contains_text(self, locator, text, timeout=10):
        """Проверить что элемент содержит текст"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.text_to_be_present_in_element(locator, text))
    
    @allure.step("Получить атрибут элемента: {attribute}")
    def get_attribute(self, locator, attribute, timeout=10):
        """Получить значение атрибута элемента"""
        element = self.find_element(locator, timeout)
        return element.get_attribute(attribute)
    
    @allure.step("Переключиться на iframe: {locator}")
    def switch_to_frame(self, locator, timeout=10):
        """Переключиться на iframe"""
        frame = self.find_element(locator, timeout)
        self.driver.switch_to.frame(frame)
        return self
    
    @allure.step("Вернуться из iframe")
    def switch_to_default_content(self):
        """Вернуться из iframe"""
        self.driver.switch_to.default_content()
        return self
    