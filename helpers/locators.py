from selenium.webdriver.common.by import By

class Locators:
    """Централизованное хранение всех локаторов для Stellar Burgers"""
    
    # ===== ХЕДЕР И НАВИГАЦИЯ =====
    HEADER_CONSTRUCTOR_LINK = (By.XPATH, "//a[p[text()='Конструктор']]")
    HEADER_FEED_LINK = (By.XPATH, "//a[p[text()='Лента Заказов']]")
    
    # ===== КОНСТРУКТОР =====
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    CONSTRUCTOR_INGREDIENTS_SECTION = (By.XPATH, "//section[contains(@class, 'BurgerIngredients_ingredients__1N8v2')]")
    
    # Ингредиенты
    INGREDIENT_ITEM = (By.XPATH, "//div[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]")
    FIRST_INGREDIENT_IMAGE = (By.XPATH, "(//div[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]//img)[1]")
    FIRST_INGREDIENT = (By.XPATH, "(//div[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    SPECIFIC_INGREDIENT_IMAGE = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")
    INGREDIENT_COUNTER = (By.XPATH, "//p[contains(@class, 'counter')]")

    # Секции ингредиентов
    BUNS_SECTION = (By.XPATH, "//h2[text()='Булки']/..")
    
    # Зона конструктора
    CONSTRUCTOR_DROP_ZONE = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    CONSTRUCTOR_ITEMS = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]//li")
    
    # Кнопка оформления
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    
    # ===== МОДАЛЬНОЕ ОКНО ИНГРЕДИЕНТА =====
    MODAL_CONTAINER = (By.XPATH, "//div[contains(@class, 'Modal_modal__container__Wo2l_')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_overlay__8H5-B')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close__mPv9p')]")
    MODAL_CONTENT = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox__sCy8X')]")
    
    # ===== ЛЕНТА ЗАКАЗОВ =====
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    FEED_SECTION = (By.XPATH, "//section[contains(@class, 'OrderFeed_orderFeed')]")
    
    # Счетчики
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p")
    
    # Заказы в работе
    ORDERS_IN_PROGRESS_SECTION = (By.XPATH, "//div[contains(@class, 'OrderFeed_orderListReady')]")
    ORDERS_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li")
    
