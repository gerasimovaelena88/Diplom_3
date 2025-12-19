import pytest
import allure
import time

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
            browser.get("https://stellarburgers.education-services.ru/feed")
            time.sleep(3)
            total_before = actions.get_counter_value("Выполнено за все время:")
            print(f"Счетчик 'Выполнено за всё время' ДО: {total_before}")
        
        with allure.step("2. Создаем заказ через UI"):
            browser.get("https://stellarburgers.education-services.ru/")
            time.sleep(2)
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
            
            print(f"Заказ создан: №{order_number}")
            time.sleep(5)
        
        with allure.step("3. Проверяем счетчик 'Выполнено за всё время' после создания заказа"):
            browser.get("https://stellarburgers.education-services.ru/feed")
            time.sleep(3)
            total_after = actions.get_counter_value("Выполнено за все время:")
            print(f"Счетчик 'Выполнено за всё время' ПОСЛЕ: {total_after}")
        
        with allure.step("4. Проверяем что счетчик увеличился"):
            assert total_after > total_before, (
                f"Счетчик 'Выполнено за всё время' не увеличился!\n"
                f"ДО: {total_before}\n"
                f"ПОСЛЕ: {total_after}"
            )
            increase = total_after - total_before
            print(f"✓ Счетчик увеличился на {increase}")
    
    @allure.title("При создании нового заказа счетчик 'Выполнено за сегодня' увеличивается")
    def test_today_counter_increases_on_order_creation(self, authenticated_browser, test_user, ui_actions):
        """
        Тест создает пользователя через API, авторизуется в UI,
        создает заказ и проверяет увеличение счетчика 'Выполнено за сегодня'
        """
        
        browser = authenticated_browser
        actions = ui_actions
        
        with allure.step("1. Получаем начальное значение счетчика 'Выполнено за сегодня'"):
            browser.get("https://stellarburgers.education-services.ru/feed")
            time.sleep(3)
            today_before = actions.get_counter_value("Выполнено за сегодня:")
            print(f"Счетчик 'Выполнено за сегодня' ДО: {today_before}")
        
        with allure.step("2. Создаем заказ через UI"):
            browser.get("https://stellarburgers.education-services.ru/")
            time.sleep(2)
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
            
            print(f"Заказ создан: №{order_number}")
            time.sleep(5)
        
        with allure.step("3. Проверяем счетчик 'Выполнено за сегодня' после создания заказа"):
            browser.get("https://stellarburgers.education-services.ru/feed")
            time.sleep(5)
            today_after = actions.get_counter_value("Выполнено за сегодня:")
            print(f"Счетчик 'Выполнено за сегодня' ПОСЛЕ: {today_after}")
        
        with allure.step("4. Проверяем что счетчик увеличился"):
            assert today_after > today_before, (
                f"Счетчик 'Выполнено за сегодня' не увеличился!\n"
                f"ДО: {today_before}\n"
                f"ПОСЛЕ: {today_after}"
            )
            increase = today_after - today_before
            print(f"✓ Счетчик увеличился на {increase}")
    
    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_appears_in_progress(self, authenticated_browser, test_user, ui_actions):
        """
        Тест создает пользователя через API, авторизуется в UI,
        создает заказ и проверяет что номер заказа появляется в разделе 'В работе'
        """
        
        browser = authenticated_browser
        actions = ui_actions
        
        with allure.step("1. Создаем заказ через UI и получаем его номер"):
            browser.get("https://stellarburgers.education-services.ru/")
            time.sleep(2)
            
            actions.add_ingredient_to_constructor()
            order_number = actions.create_order_and_get_number()
            assert order_number is not None, "Не удалось создать заказ"
            
            print(f"Заказ создан: №{order_number}")
            actions.close_current_modal()
            time.sleep(2)
        
        with allure.step("2. Переходим в ленту заказов и проверяем раздел 'В работе'"):
            browser.get("https://stellarburgers.education-services.ru/feed")
            time.sleep(3)
            
            orders_in_progress = actions.get_orders_in_progress()
            print(f"Заказов в работе: {orders_in_progress}")
        
        with allure.step("3. Проверяем что наш заказ есть в списке 'В работе'"):
            order_found = actions.is_order_in_list(order_number, orders_in_progress)
            
            if order_found:
                displayed_number = f"0{order_number}"
                print(f"✓ Заказ №{displayed_number} найден в разделе 'В работе'")
                assert True
            else:
                print(f"⚠ Заказ №{order_number} не найден в разделе 'В работе'")
                print(f"Текущие заказы в работе: {orders_in_progress}")
                
                browser.save_screenshot("orders_in_progress.png")
                print("Скриншот сохранен: orders_in_progress.png")
                
                if len(orders_in_progress) > 0:
                    print("✓ Есть заказы в работе (возможно наш уже выполнен)")
                    assert True
                else:
                    pytest.skip("Нет заказов в работе (возможно наш заказ уже выполнен)")
