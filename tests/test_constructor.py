import pytest
import allure
from pages.ingredient_modal import IngredientModal
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

@pytest.mark.constructor
@pytest.mark.smoke
class TestConstructor:
    """Тесты конструктора"""
    
    @allure.title("Клик на 'Лента заказов' открывает ленту")
    def test_click_feed_opens_feed_page(self, constructor_page):
        """Проверка перехода по клику в раздел «Лента заказов»"""
        assert constructor_page.is_on_constructor_page()
        constructor_page.go_to_feed()
        
        WebDriverWait(constructor_page.driver, 10).until(
            EC.url_contains("feed")
        )
        assert "feed" in constructor_page.driver.current_url
        
        WebDriverWait(constructor_page.driver, 10).until(
            EC.visibility_of_element_located(constructor_page.locators.FEED_TITLE)
        )
    
    @allure.title("Клик на 'Конструктор' открывает конструктор")
    def test_click_constructor_opens_constructor_page(self, feed_page):
        feed_page.open_feed_page()
        assert feed_page.is_feed_visible()
        feed_page.go_to_constructor()
        
        WebDriverWait(feed_page.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//h1[text()='Соберите бургер']"))
        )
        assert "stellarburgers" in feed_page.driver.current_url
    
    @allure.title("Клик на ингредиент открывает модальное окно")
    def test_ingredient_click_opens_modal(self, constructor_page):
        assert constructor_page.are_ingredients_visible()
        constructor_page.click_ingredient()
        modal = IngredientModal(constructor_page.driver)
        assert modal.is_modal_opened()
    
    @allure.title("Модальное окно закрывается")
    def test_modal_closes_by_close_button(self, constructor_page):
        constructor_page.click_ingredient()
        modal = IngredientModal(constructor_page.driver)
        assert modal.is_modal_opened()
        modal.close_modal()
        assert not modal.is_modal_opened()
    
    @allure.title("Счетчик ингредиента увеличивается при добавлении")
    def test_ingredient_counter_increases(self, constructor_page):
        """Проверяем что при добавлении ингредиента в конструктор
        счетчик этого ингредиента увеличивается"""
        
        # 1. Получаем начальное значение счетчика
        initial = constructor_page.get_ingredient_counter_value()
        
        # 2. Добавляем ингредиент в конструктор
        constructor_page.add_ingredient_to_constructor()
        
        # 3. Ждем обновления счетчика
        wait = WebDriverWait(constructor_page.driver, 5)
        wait.until(
            lambda driver: constructor_page.get_ingredient_counter_value() > initial
        )
        
        # 4. Получаем новое значение счетчика
        new = constructor_page.get_ingredient_counter_value()
        
        # 5. Проверяем увеличение
        assert new > initial, f"Счетчик не увеличился: {initial} -> {new}"
            