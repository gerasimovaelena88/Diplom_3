import allure
import requests

class ApiClient:
    def __init__(self, base_url="https://stellarburgers.education-services.ru/api"):
        """Инициализация клиента API с сессией для сохранения состояния"""
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None
        
        # Определяем endpoints внутри класса
        self.endpoints = {
            'REGISTER': f"{base_url}/auth/register",
            'LOGIN': f"{base_url}/auth/login", 
            'USER': f"{base_url}/auth/user",
            'INGREDIENTS': f"{base_url}/ingredients",
            'ORDERS': f"{base_url}/orders",
            'ALL_ORDERS': f"{base_url}/orders/all"
        }
    
    def _clean_token(self, token):
        """Удаляет префикс 'Bearer ' из токена"""
        return token.replace('Bearer ', '') if token else token
    
    def _get_headers(self, auth=True):
        """Возвращает заголовки для HTTP запроса с опциональной авторизацией"""
        headers = {'Content-Type': 'application/json'}
        if auth and self.token:
            # Очищаем токен от 'Bearer ' перед добавлением в заголовок
            clean_token = self._clean_token(self.token)
            headers['Authorization'] = f'Bearer {clean_token}'
        return headers
    
    @allure.step("Создание пользователя: {email}")
    def create_user(self, email, password, name):
        """Создает нового пользователя в системе"""
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        response = self.session.post(self.endpoints['REGISTER'], json=payload)
        
        # Сохраняем токен после создания пользователя
        if response.status_code == 200:
            self.token = response.json().get('accessToken')
            self.token = self._clean_token(self.token)
        
        return response
    
    @allure.step("Авторизация пользователя: {email}")
    def login_user(self, email, password):
        """Выполняет вход пользователя в систему"""
        payload = {
            "email": email,
            "password": password
        }
        response = self.session.post(self.endpoints['LOGIN'], json=payload)
        
        if response.status_code == 200:
            # Получаем токен из ответа и сохраняем его
            self.token = response.json().get('accessToken')
            # Очищаем токен от префикса 'Bearer ' при сохранении
            self.token = self._clean_token(self.token)
        
        return response
    
    @allure.step("Создание заказа с ингредиентами: {ingredients}")
    def create_order(self, ingredients, auth=True):
        """Создает заказ с указанными ингредиентами"""
        payload = {"ingredients": ingredients}
        headers = self._get_headers(auth)
        
        return self.session.post(self.endpoints['ORDERS'], json=payload, headers=headers)
    
    @allure.step("Получение списка доступных ингредиентов")
    def get_ingredients(self):
        """Получает список всех доступных ингредиентов"""
        return self.session.get(self.endpoints['INGREDIENTS'])
    
    @allure.step("Удаление пользователя")
    def delete_user(self):
        """Удаляет пользователя (используется для очистки тестовых данных)"""
        if self.token:
            headers = self._get_headers()
            response = self.session.delete(self.endpoints['USER'], headers=headers)
            # Очищаем токен после удаления
            self.token = None
            return response
        return None
    