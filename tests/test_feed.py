import pytest
import allure
from helpers.urls import Urls
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Лента заказов")
@allure.story("Проверка работы ленты заказов")
class TestFeed:
    
    @allure.title("При создании нового заказа счетчик 'Выполнено за всё время' увеличивается")
    def test_total_counter_increases_on_order_creation(self, authenticated_browser, test_user, ui_actions):
        """
        Тест создает пользователя через API, авторизуется в UI,
        создает заказ и проверяет увеличение счетчика 'Выполнено за всё время'
        """
        
        browser = authenticated_browser
        actions = ui_actions
        
        with allure.step("1. Получаем начальное значение счетчика 'Выполнено за всё время'"):
            browser.get(Urls.FEED_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_contains("/feed")
            )
            total_before = actions.get_counter_value("Выполнено за все время:")
        
        with allure.step("2. Создаем заказ через UI"):
            browser.get(Urls.MAIN_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_to_be(Urls.MAIN_PAGE)
            )
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
        
        with allure.step("3. Проверяем счетчик 'Выполнено за всё время' после создания заказа"):
            browser.get(Urls.FEED_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_contains("/feed")
            )
            total_after = actions.get_counter_value("Выполнено за все время:")
        
        with allure.step("4. Проверяем что счетчик увеличился"):
            assert total_after > total_before, (
                f"Счетчик 'Выполнено за всё время' не увеличился!\n"
                f"ДО: {total_before}\n"
                f"ПОСЛЕ: {total_after}"
                f"Разница: {total_after - total_before}"
            )
    
    @allure.title("При создании нового заказа счетчик 'Выполнено за сегодня' увеличивается")
    def test_today_counter_increases_on_order_creation(self, authenticated_browser, test_user, ui_actions):
        """
        Тест создает пользователя через API, авторизуется в UI,
        создает заказ и проверяет увеличение счетчика 'Выполнено за сегодня'
        """
        
        browser = authenticated_browser
        actions = ui_actions
        
        with allure.step("1. Получаем начальное значение счетчика 'Выполнено за сегодня'"):
            browser.get(Urls.FEED_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_contains("/feed")
            )
            today_before = actions.get_counter_value("Выполнено за сегодня:")
        
        with allure.step("2. Создаем заказ через UI"):
            browser.get(Urls.MAIN_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_to_be(Urls.MAIN_PAGE)
            )
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
        
        with allure.step("3. Проверяем счетчик 'Выполнено за сегодня' после создания заказа"):
            browser.get(Urls.FEED_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_contains("/feed")
            )
            today_after = actions.get_counter_value("Выполнено за сегодня:")
        
        with allure.step("4. Проверяем что счетчик увеличился"):
            assert today_after > today_before, (
                f"Счетчик 'Выполнено за сегодня' не увеличился!\n"
                f"ДО: {today_before}\n"
                f"ПОСЛЕ: {today_after}"
                f"Разница: {today_after - today_before}"
            )
    
    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_appears_in_progress(self, authenticated_browser, test_user, ui_actions):
        """
        Тест создает пользователя через API, авторизуется в UI,
        создает заказ и проверяет что номер заказа появляется в разделе 'В работе'
        """
        
        browser = authenticated_browser
        actions = ui_actions
        
        with allure.step("1. Создаем заказ через UI и получаем его номер"):
            browser.get(Urls.MAIN_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_to_be(Urls.MAIN_PAGE)
            )
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
            
            actions.close_current_modal()
        
        with allure.step("2. Переходим в ленту заказов"):
            browser.get(Urls.FEED_PAGE)
            WebDriverWait(browser, 10).until(
            EC.url_contains("/feed")
            )
        
        with allure.step("3. Проверяем что наш заказ есть в списке 'В работе'"):
            # Форматируем номер для сравнения
            formatted_order_number = f"0{order_number}"

            wait = WebDriverWait(browser, 30)
            wait.until(
                lambda driver: formatted_order_number in actions.get_orders_in_progress()
            )

            # Получаем список заказов в работе
            orders_in_progress = actions.get_orders_in_progress()
            
            # Проверяем, что заказ в списке (однозначная проверка)
            assert formatted_order_number in orders_in_progress


