import allure
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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
            self.click(self.locators.MODAL_CLOSE_BUTTON, timeout=2)
            
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located(self.locators.MODAL_OVERLAY)
            )
            return True
            
        except:
            try:
                self.press_escape()
                
                # Ждем закрытия после ESC
                WebDriverWait(self.driver, 3).until(
                    EC.invisibility_of_element_located(self.locators.MODAL_OVERLAY)
                )
                return True
                
            except:
                return False
                