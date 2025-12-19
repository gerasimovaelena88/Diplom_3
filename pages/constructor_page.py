import allure
import time
from pages.base_page import BasePage
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

class ConstructorPage(BasePage):
    """Page Object для страницы конструктора"""
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        """Открыть главную страницу"""
        self.open("/")
        time.sleep(2)
    
    @allure.step("Перейти в раздел 'Конструктор'")
    def go_to_constructor(self):
        """Кликнуть на раздел 'Конструктор'"""
        if not self.is_on_constructor_page():
            self.click(self.locators.HEADER_CONSTRUCTOR_LINK)
            time.sleep(2)
    
    @allure.step("Перейти в раздел 'Лента заказов'")
    def go_to_feed(self):
        """Кликнуть на раздел 'Лента заказов'"""
        self.click(self.locators.HEADER_FEED_LINK)
        time.sleep(3)
    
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
        
        # Даем время на загрузку
        time.sleep(2)
        
        # Пробуем разные стратегии
        from selenium.webdriver.common.by import By
        strategies = [
            (self.locators.SPECIFIC_INGREDIENT_IMAGE, "изображение с alt"),
            (self.locators.FIRST_INGREDIENT_IMAGE, "первое изображение")
        ]
        
        for locator, description in strategies:
            try:
                element = self.find_element(locator, timeout=2)
                print(f"Найден элемент: {description}")
                
                # Кликаем через JavaScript
                self.driver.execute_script("arguments[0].click();", element)
                print(f"✓ Клик на {description} выполнен через JavaScript")
                time.sleep(2)
                return True
            except Exception as e:
                print(f"✗ Ошибка при клике на {description}: {e}")
                continue
        
        raise Exception("Не удалось кликнуть на ингредиент")
    
    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter_value(self):
        """Получить значение счетчика у первого ингредиента"""
        try:
            if self.is_element_visible(self.locators.INGREDIENT_COUNTER, timeout=2):
                counter_element = self.find_element(self.locators.INGREDIENT_COUNTER, timeout=2)
                counter_text = counter_element.text.strip()
                return int(counter_text) if counter_text and counter_text.isdigit() else 0
            return 0
        except:
            return 0

    @allure.step("Добавить первый ингредиент в конструктор")
    def add_ingredient_to_constructor(self):
        """Перетащить первый ингредиент в зону конструктора"""
        
        # Находим первый ингредиент
        ingredient = self.find_element(self.locators.FIRST_INGREDIENT, timeout=3)
        
        # Находим зону конструктора
        constructor_zone = self.find_element(self.locators.CONSTRUCTOR_DROP_ZONE, timeout=3)
        
        # Выполняем Drag & Drop
        print(f"Перетаскиваем ингредиент в конструктор...")
        action_chains = ActionChains(self.driver)
        action_chains.drag_and_drop(ingredient, constructor_zone).perform()
        
        # Даем время на анимацию
        time.sleep(1)
        
        print("✓ Ингредиент добавлен в конструктор")
        return True
    
    