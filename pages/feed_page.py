import allure
import time
from pages.base_page import BasePage

class FeedPage(BasePage):
    """Page Object для страницы ленты заказов"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть ленту заказов")
    def open_feed_page(self):
        """Открыть страницу ленты заказов"""
        self.open("/feed")
        time.sleep(3)
    
    @allure.step("Проверить видимость ленты")
    def is_feed_visible(self):
        """Проверить видимость ленты заказов"""
        return self.is_element_visible(self.locators.FEED_TITLE, timeout=5)
    
    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        """Кликнуть на раздел 'Конструктор'"""
        self.click(self.locators.HEADER_CONSTRUCTOR_LINK)
        