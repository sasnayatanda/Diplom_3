from selenium.webdriver.common.by import By
from .base_page import BasePage


class MainPage(BasePage):
    # Основные локаторы главной страницы
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    
    # Локаторы для ингредиентов
    BUN_INGREDIENT = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']")  # Флюоресцентная булка
    SAUCE_INGREDIENT = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa72']")  # Соус Spicy-X
    FILLING_INGREDIENT = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa7a']")  # Мясо бессмертных моллюсков
    
    # Локаторы для модального окна и счетчиков
    INGREDIENT_DETAILS_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    INGREDIENT_COUNTER = (By.XPATH, "//a[@href='/ingredient/61c0c5a71d1f82001bdaaa6d']//div[contains(@class, 'counter_counter__')]")
    
    # Локаторы для конструктора заказа
    CONSTRUCTOR_DROP_AREA = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket__list')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    
    # Локаторы для подтверждения заказа
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal_opened')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

    def click_constructor(self):
        # Переходим в конструктор
        self.click_element(self.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        # Переходим в ленту заказов
        self.click_element(self.ORDER_FEED_BUTTON)

    def click_personal_account(self):
        # Переходим в личный кабинет
        self.click_element(self.PERSONAL_ACCOUNT_BUTTON)

    def add_bun_to_constructor(self):
        # Добавляем булку в конструктор
        self.drag_and_drop(self.BUN_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    def add_sauce_to_constructor(self):
        # Добавляем соус в конструктор
        self.drag_and_drop(self.SAUCE_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    def add_filling_to_constructor(self):
        # Добавляем начинку в конструктор
        self.drag_and_drop(self.FILLING_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    def click_ingredient(self):
        # Кликаем на ингредиент для просмотра деталей
        self.click_element(self.BUN_INGREDIENT)

    def close_modal(self):
        # Закрываем модальное окно
        self.click_element(self.MODAL_CLOSE_BUTTON)

    def is_modal_visible(self):
        # Проверяем видимость модального окна
        try:
            self.wait_for_element_visible(self.INGREDIENT_DETAILS_MODAL, 5)
            return True
        except:
            return False

    def get_ingredient_counter(self):
        # Получаем значение счетчика ингредиента
        try:
            counter = self.find_element(self.INGREDIENT_COUNTER)
            return int(counter.text) if counter.text else 0
        except:
            return 0

    def create_order(self):
        # Создаем заказ
        self.click_element(self.ORDER_BUTTON)

    def is_order_created(self):
        # Проверяем создание заказа
        try:
            self.wait_for_element_visible(self.ORDER_MODAL, 10)
            return True
        except:
            return False

    def get_order_number(self):
        # Получаем номер заказа
        element = self.find_element(self.ORDER_NUMBER)
        return element.text

    def drag_and_drop(self, source_locator, target_locator):
        # Реализация drag and drop через JavaScript
        source_element = self.find_element(source_locator)
        target_element = self.find_element(target_locator)
        
        self.driver.execute_script("""
            function createEvent(typeOfEvent) {
                var event = document.createEvent("CustomEvent");
                event.initCustomEvent(typeOfEvent, true, true, null);
                event.dataTransfer = {
                    data: {},
                    setData: function (key, value) {
                        this.data[key] = value;
                    },
                    getData: function (key) {
                        return this.data[key];
                    }
                };
                return event;
            }
            
            function dispatchEvent(element, event, transferData) {
                if (transferData !== undefined) {
                    event.dataTransfer = transferData;
                }
                if (element.dispatchEvent) {
                    element.dispatchEvent(event);
                } else if (element.fireEvent) {
                    element.fireEvent("on" + event.type, event);
                }
            }
            
            var source = arguments[0];
            var target = arguments[1];
            var dragStartEvent = createEvent('dragstart');
            dispatchEvent(source, dragStartEvent);
            var dropEvent = createEvent('drop');
            dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);
            var dragEndEvent = createEvent('dragend');
            dispatchEvent(source, dragEndEvent, dragStartEvent.dataTransfer);
        """, source_element, target_element)