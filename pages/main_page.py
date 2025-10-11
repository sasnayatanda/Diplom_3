from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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

    @allure.step("Кликнуть на кнопку 'Конструктор'")
    def click_constructor(self):
        # Переходим в конструктор
        self.click_element(self.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть на кнопку 'Лента Заказов'")
    def click_order_feed(self):
        # Переходим в ленту заказов
        self.click_element(self.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть на кнопку 'Личный Кабинет'")
    def click_personal_account(self):
        # Переходим в личный кабинет
        self.click_element(self.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Добавить булку в конструктор")
    def add_bun_to_constructor(self):
        # Добавляем булку в конструктор
        self.drag_and_drop(self.BUN_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    @allure.step("Добавить соус в конструктор")
    def add_sauce_to_constructor(self):
        # Добавляем соус в конструктор
        self.drag_and_drop(self.SAUCE_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    @allure.step("Добавить начинку в конструктор")
    def add_filling_to_constructor(self):
        # Добавляем начинку в конструктор
        self.drag_and_drop(self.FILLING_INGREDIENT, self.CONSTRUCTOR_DROP_AREA)

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        # Кликаем на ингредиент для просмотра деталей
        self.click_element(self.BUN_INGREDIENT)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        # Закрываем модальное окно
        self.click_element(self.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить видимость модального окна")
    def is_modal_visible(self):
        # Проверяем видимость модального окна
        try:
            self.wait_for_element_visible(self.INGREDIENT_DETAILS_MODAL, 5)
            return True
        except:
            return False

    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter(self):
        # Получаем значение счетчика ингредиента
        try:
            counter = self.find_element(self.INGREDIENT_COUNTER)
            return int(counter.text) if counter.text else 0
        except:
            return 0

    @allure.step("Создать заказ")
    def create_order(self):
        # Создаем заказ
        self.click_element(self.ORDER_BUTTON)

    @allure.step("Проверить создание заказа")
    def is_order_created(self):
        # Проверяем создание заказа
        try:
            self.wait_for_element_visible(self.ORDER_MODAL, 10)
            return True
        except:
            return False

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        # Получаем номер заказа
        element = self.find_element(self.ORDER_NUMBER)
        return element.text
    
    @allure.step("Проверить видимость кнопки оформления заказа")
    def is_order_button_visible(self):
        # Проверяем видимость кнопки оформления заказа
        try:
            self.wait_for_element_visible(self.ORDER_BUTTON, 5)
            return True
        except:
            return False

    @allure.step("Ожидать видимость модального окна")
    def wait_for_modal_visible(self):
        # Ожидаем видимость модального окна
        self.wait_for_element_visible(self.INGREDIENT_DETAILS_MODAL)
        
    @allure.step("Ожидать исчезновение модального окна")
    def wait_for_modal_invisible(self, time=5):
        # Ожидаем исчезновение модального окна
        try:
            WebDriverWait(self.driver, time).until(
                EC.invisibility_of_element_located(self.INGREDIENT_DETAILS_MODAL),
                message="Модальное окно не исчезло"
            )
            return True
        except:
            return False

    @allure.step("Ожидать увеличение счетчика ингредиента")
    def wait_for_ingredient_counter_increase(self, initial_count, time=10):
        # Ожидаем увеличение счетчика ингредиента
        try:
            WebDriverWait(self.driver, time).until(
                lambda driver: self.get_ingredient_counter() > initial_count,
                message="Счетчик ингредиента не увеличился"
            )
            return True
        except:
            return False