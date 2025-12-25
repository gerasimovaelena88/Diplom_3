import allure
import time
import re
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class UIActions:
    """Вспомогательные методы для UI взаимодействий"""

    def __init__(self, driver):
        self.driver = driver
    
    @staticmethod
    @allure.step("Прокрутить страницу к элементу")
    def scroll_to_element(driver, element):
        driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step("Получить значение счетчика по тексту метки: {label_text}")
    def get_counter_value(self, label_text):
        """Получить значение счетчика по тексту метки"""
        try:
            # Ищем элемент с текстом метки
            label_xpath = f"//p[contains(text(), '{label_text}')]"
            label = self.driver.find_element(By.XPATH, label_xpath)
            
            # Получаем следующий элемент (счетчик)
            counter = label.find_element(By.XPATH, "following-sibling::p")
            
            # Извлекаем текст и преобразуем в число
            counter_text = counter.text.strip().replace(' ', '')
            return int(counter_text) if counter_text.isdigit() else 0
        except Exception as e:
            print(f"Ошибка при получении счетчика '{label_text}': {e}")
            return 0
    
    @allure.step("Добавить ингредиент в конструктор")
    def add_ingredient_to_constructor(self):
        """Добавить ингредиент в конструктор"""
        try:
            time.sleep(2)
            ingredient = self.driver.find_element(
                By.XPATH, "(//div[contains(@class, 'BurgerIngredient_ingredient')])[1]"
            )
            constructor = self.driver.find_element(
                By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]"
            )
            ActionChains(self.driver).drag_and_drop(ingredient, constructor).perform()
            time.sleep(1)
            return True
        except:
            return False

    @allure.step("Оформить заказ")
    def create_order_and_get_number(self):
        """Оформить заказ и получить номер"""
        try:
            # Нажимаем кнопку оформления
            self.driver.find_element(
                By.XPATH, "//button[contains(text(), 'Оформить заказ')]"
            ).click()
            
            time.sleep(5)  # Ждем модальное окно
            
            # Получаем текст модального окна
            modal = self.driver.find_element(
                By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox')]"
            )
            
            # Извлекаем первый номер (номер заказа)
            import re
            numbers = re.findall(r'\d+', modal.text)
            
            if numbers:
                order_number = int(numbers[0])
                print(f"Заказ оформлен: №{order_number}")
                return order_number
            
            print("Не удалось получить номер заказа")
            return None
                
        except Exception as e:
            print(f"Ошибка при оформлении заказа: {e}")
            return None
    
    @allure.step("Получить список заказов в работе")
    def get_orders_in_progress(self):
        """Получить список номеров заказов в разделе 'В работе'"""
        try:
            # Основной локатор для списка заказов
            ul_element = self.driver.find_element(
                By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]"
            )
            
            # Получаем все элементы списка
            order_elements = ul_element.find_elements(By.TAG_NAME, "li")
            
            # Собираем номера заказов
            return [elem.text.strip() for elem in order_elements if elem.text.strip()]
            
        except Exception:
            # Если не нашли список заказов, возвращаем пустой список
            return []
    
    @allure.step("Закрыть модальное окно")
    def close_current_modal(self):
        """Закрыть текущее модальное окно"""
        try:
            # Пробуем нажать ESC
            self.driver.find_element(By.TAG_NAME, 'body').send_keys('\ue00c')
            time.sleep(1)
            return True
        except Exception as e:
            print(f"Ошибка при закрытии модального окна: {e}")
            return False
    
    @allure.step("Проверить наличие заказа {order_number} в списке")
    def is_order_in_list(self, order_number, orders_list):
        """Проверить наличие заказа в списке"""
        ui_format = f"0{order_number}"  # Формат отображения в UI
        
        for order_text in orders_list:
            if order_text.strip() == ui_format:
                return True
        
        return False