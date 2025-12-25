import os


class Urls:
    """Класс для работы с URL проекта"""
    
    # Базовый URL - можно переопределить через переменную окружения
    BASE_URL = os.getenv("BASE_URL", "https://stellarburgers.education-services.ru")
    
    # UI страницы
    MAIN_PAGE = f"{BASE_URL}/"
    FEED_PAGE = f"{BASE_URL}/feed"
    LOGIN_PAGE = f"{BASE_URL}/login"
    REGISTER_PAGE = f"{BASE_URL}/register"
    FORGOT_PASSWORD_PAGE = f"{BASE_URL}/forgot-password"
    PROFILE_PAGE = f"{BASE_URL}/account/profile"
    ORDER_HISTORY_PAGE = f"{BASE_URL}/account/order-history"
    
    # API endpoints
    API_BASE = f"{BASE_URL}/api"
    API_AUTH_REGISTER = f"{API_BASE}/auth/register"
    API_AUTH_LOGIN = f"{API_BASE}/auth/login"
    API_AUTH_USER = f"{API_BASE}/auth/user"
    API_INGREDIENTS = f"{API_BASE}/ingredients"
    API_ORDERS = f"{API_BASE}/orders"
    API_ALL_ORDERS = f"{API_BASE}/orders/all"
    