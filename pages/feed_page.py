import allure
import time
import re
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FeedPage(BasePage):
    """Page Object для страницы ленты заказов"""
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Проверить видимость ленты заказов")
    def is_feed_visible(self):
        """Проверить видимость ленты заказов"""
        return self.is_element_visible(self.locators.FEED_TITLE, timeout=5)
    
    @allure.step("Открыть ленту заказов")
    def open_feed_page(self):
        """Открыть страницу ленты заказов"""
        self.open("/feed")
        WebDriverWait(self.driver, 10).until(
        EC.visibility_of_element_located(self.locators.FEED_TITLE)
        )
        return self
    
    @allure.step("Получить значение счетчика 'Выполнено за всё время'")
    def get_total_counter_value(self):
        """Получить значение счетчика 'Выполнено за всё время'"""
        if self.is_element_visible(self.locators.TOTAL_COUNTER, timeout=5):
            counter_text = self.get_text(self.locators.TOTAL_COUNTER)
            numbers = re.findall(r'[\d,]+', counter_text)
            if numbers:
                return int(numbers[0].replace(',', ''))
        return 0
    
    @allure.step("Получить значение счетчика 'Выполнено за сегодня'")
    def get_today_counter_value(self):
        """Получить значение счетчика 'Выполнено за сегодня'"""
        if self.is_element_visible(self.locators.TODAY_COUNTER, timeout=5):
            counter_text = self.get_text(self.locators.TODAY_COUNTER)
            numbers = re.findall(r'[\d,]+', counter_text)
            if numbers:
                return int(numbers[0].replace(',', ''))
        return 0
    
    @allure.step("Получить заказы 'В работе'")
    def get_orders_in_progress(self):
        """Получить список заказов в разделе 'В работе'"""
        try:
            if self.is_element_visible(self.locators.ORDERS_IN_PROGRESS, timeout=5):
                progress_text = self.get_text(self.locators.ORDERS_IN_PROGRESS)
                orders = re.findall(r'\d+', progress_text)
                return orders
        except:
            pass
        return []
    
    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        """Кликнуть на раздел 'Конструктор'"""
        self.click(self.locators.HEADER_CONSTRUCTOR_LINK)
        
        # Ждем загрузки конструктора
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.locators.CONSTRUCTOR_TITLE)
        )
        
        return self