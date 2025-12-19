import allure
import time
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class IngredientModal(BasePage):
    """Page Object для модального окна ингредиента"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Проверить открытие модального окна")
    def is_modal_opened(self):
        """Проверить видимость модального окна"""
        return self.is_element_visible(self.locators.MODAL_CONTAINER, timeout=5)
    
    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        """Закрыть модальное окно"""
        try:
            # Пробуем крестик
            close_button = self.find_element(self.locators.MODAL_CLOSE_BUTTON, timeout=2)
            self.driver.execute_script("arguments[0].click();", close_button)
            time.sleep(1)
            return True
        except:
            # Если не нашли крестик, пробуем ESC
            try:
                self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                time.sleep(1)
                return True
            except:
                return False
            