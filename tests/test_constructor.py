import pytest
import allure
import time


class TestConstructor:
    @allure.feature("Конструктор бургеров")
    @allure.story("Навигация по разделам")
    @allure.title("Проверка перехода в раздел Конструктор")
    def test_click_constructor(self, main_page):
        # Проверяем переход в конструктор из ленты заказов
        main_page.click_order_feed()
        main_page.click_constructor()
        
        # Убеждаемся, что кнопка оформления заказа видна
        assert main_page.find_element(main_page.ORDER_BUTTON) is not None
        allure.attach(main_page.driver.get_screenshot_as_png(), name="constructor_page", attachment_type=allure.attachment_type.PNG)

    @allure.feature("Конструктор бургеров")
    @allure.story("Навигация по разделам")
    @allure.title("Проверка перехода в раздел Лента заказов")
    def test_click_order_feed(self, main_page, order_feed_page):
        # Проверяем переход в ленту заказов
        main_page.click_order_feed()
        
        # Убеждаемся, что счетчики заказов отображаются
        assert order_feed_page.find_element(order_feed_page.TOTAL_ORDERS_COUNT) is not None
        allure.attach(main_page.driver.get_screenshot_as_png(), name="order_feed_page", attachment_type=allure.attachment_type.PNG)

    @allure.feature("Конструктор бургеров")
    @allure.story("Детали ингредиентов")
    @allure.title("Проверка открытия модального окна с деталями ингредиента")
    def test_ingredient_modal_open(self, main_page):
        # Проверяем открытие модального окна при клике на ингредиент
        main_page.click_ingredient()
        assert main_page.is_modal_visible()
        allure.attach(main_page.driver.get_screenshot_as_png(), name="ingredient_modal", attachment_type=allure.attachment_type.PNG)

    @allure.feature("Конструктор бургеров")
    @allure.story("Детали ингредиентов")
    @allure.title("Проверка закрытия модального окна")
    def test_ingredient_modal_close(self, main_page):
        # Проверяем закрытие модального окна
        main_page.click_ingredient()
        main_page.wait_for_element_visible(main_page.INGREDIENT_DETAILS_MODAL)
        main_page.close_modal()
        
        # Ждем немного перед проверкой
        time.sleep(1)
        assert not main_page.is_modal_visible()

    @allure.feature("Конструктор бургеров")
    @allure.story("Счетчики ингредиентов")
    @allure.title("Проверка увеличения счетчика ингредиента")
    def test_ingredient_counter_increase(self, main_page):
        # Проверяем увеличение счетчика при добавлении ингредиента
        initial_count = main_page.get_ingredient_counter()
        
        # Добавляем ингредиент в конструктор
        main_page.add_bun_to_constructor()
        
        # Ждем обновления счетчика
        time.sleep(2)
        new_count = main_page.get_ingredient_counter()
        
        assert new_count > initial_count
        allure.attach(main_page.driver.get_screenshot_as_png(), name="ingredient_counter", attachment_type=allure.attachment_type.PNG)