import allure
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from helpers.locators import Locators
from helpers.ui_actions import UIActions
from helpers.test_data import TestData

class BasePage:
    """Базовый класс для всех страниц с использованием helpers"""
    
    def __init__(self, driver):
        self.driver = driver
        self.locators = Locators()  
        self.actions = UIActions(driver)   
        self.data = TestData()       
        self.base_url = TestData.BASE_URL  # Используем константу из TestData
    
    def open(self, path=""):
        """Открыть страницу"""
        url = f"{self.base_url}{path}"
        with allure.step(f"Открываю {url}"):
            self.driver.get(url)
            time.sleep(self.data.SHORT_TIMEOUT)
    
    def find_element(self, locator, timeout=10):
        """Найти элемент с ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=10):
        """Найти все элементы с ожиданием"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator, timeout=10):
        """Кликнуть по элементу"""
        with allure.step(f"Кликаем по элементу: {locator}"):
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
    
    def is_element_visible(self, locator, timeout=10):
        """Проверить видимость элемента"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def get_text(self, locator, timeout=10):
        """Получить текст элемента"""
        element = self.find_element(locator, timeout)
        return element.text.strip()
    