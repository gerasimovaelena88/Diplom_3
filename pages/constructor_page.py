import allure
import time
import re
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ConstructorPage(BasePage):
    """Page Object для страницы конструктора"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        """Открыть главную страницу"""
        return self.open("/")
    
    @allure.step("Перейти в раздел 'Конструктор'")
    def go_to_constructor(self):
        """Кликнуть на раздел 'Конструктор'"""
        if not self.is_on_constructor_page():
            self.click(self.locators.HEADER_CONSTRUCTOR_LINK)
            WebDriverWait(self.driver, 10).until(
            lambda driver: self.is_on_constructor_page()
        )
        return self
    
    @allure.step("Перейти в раздел 'Лента заказов'")
    def go_to_feed(self):
        """Кликнуть на раздел 'Лента заказов'"""
        # Сначала закрываем возможное модальное окно
        try:
            if self.is_element_visible(self.locators.MODAL_OVERLAY, timeout=2):
                self.close_current_modal()
        except:
            pass  # Нет модального окна - ок
        
        # Кликаем через JavaScript чтобы обойти возможные overlay
        element = self.find_element(self.locators.HEADER_FEED_LINK)
        self.driver.execute_script("arguments[0].click();", element)
        
        # Ждем загрузки ленты
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.locators.FEED_TITLE))
        
        return self
    
    @allure.step("Проверить, что на странице конструктора")
    def is_on_constructor_page(self):
        """Проверить заголовок конструктора"""
        return self.is_element_visible(self.locators.CONSTRUCTOR_TITLE, timeout=5)
    
    @allure.step("Проверить, что ингредиенты отображаются")
    def are_ingredients_visible(self):
        """Проверить видимость секции с ингредиентами"""
        return self.is_element_visible(self.locators.CONSTRUCTOR_INGREDIENTS_SECTION, timeout=5)
    
    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        """Кликнуть на первый ингредиент"""
        print("Кликаем на ингредиент...")
        
        # Ждем и кликаем на конкретное изображение
        self.click_via_js(self.locators.SPECIFIC_INGREDIENT_IMAGE)
        print("✓ Клик на изображение с alt выполнен через JavaScript")
        
        # Ждем открытия модального окна
        WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.locators.MODAL_CONTAINER)
        )
        
        return True
    
    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter_value(self):
        """Получить значение счетчика у первого ингредиента"""
        try:
            if self.is_element_visible(self.locators.INGREDIENT_COUNTER, timeout=2):
                counter_text = self.get_text(self.locators.INGREDIENT_COUNTER, timeout=2)
                return int(counter_text) if counter_text and counter_text.isdigit() else 0
            return 0
        except:
            return 0

    @allure.step("Добавить первый ингредиент в конструктор")
    def add_ingredient_to_constructor(self):
        """Перетащить первый ингредиент в зону конструктора"""
        print("Перетаскиваем ингредиент в конструктор...")
        
        # Используем drag_and_drop из BasePage
        self.drag_and_drop(
            self.locators.FIRST_INGREDIENT,
            self.locators.CONSTRUCTOR_DROP_ZONE,
            timeout=3
        )

        WebDriverWait(self.driver, 5).until(
        EC.presence_of_element_located(self.locators.CONSTRUCTOR_ITEMS)
        )
        
        print("✓ Ингредиент добавлен в конструктор")
        return True
    
    @allure.step("Создать заказ и получить номер")
    def create_order_and_get_number(self):
        """Создать заказ и получить его номер"""
        self.click(self.locators.ORDER_BUTTON)
        
        # Ждем модального окна
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.locators.ORDER_MODAL)
        )
        
        # Получаем номер заказа
        order_text = self.get_text(self.locators.ORDER_NUMBER, timeout=10)
        numbers = re.findall(r'\d+', order_text)
        
        if numbers:
            return int(numbers[0])
        
        return None
    
    @allure.step("Закрыть текущее модальное окно")
    def close_current_modal(self):
        """Закрыть текущее модальное окно"""
        self.click(self.locators.MODAL_CLOSE_BUTTON)
        wait = WebDriverWait(self.driver, 5)
        wait.until(EC.invisibility_of_element_located(self.locators.MODAL_OVERLAY))
        return self
    