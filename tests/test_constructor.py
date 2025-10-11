import pytest
import allure


class TestConstructor:
    @allure.feature("Конструктор бургеров")
    @allure.story("Навигация по разделам")
    @allure.title("Проверка перехода в раздел Конструктор")
    def test_click_constructor(self, login):
        # Проверяем переход в конструктор из ленты заказов
        login.click_order_feed()
        login.click_constructor()
        
        # Убеждаемся, что кнопка оформления заказа видна
        assert login.is_order_button_visible()

    @allure.feature("Конструктор бургеров")
    @allure.story("Навигация по разделам")
    @allure.title("Проверка перехода в раздел Лента заказов")
    def test_click_order_feed(self, login, order_feed_page):
        # Проверяем переход в ленту заказов
        login.click_order_feed()
        
        # Убеждаемся, что счетчики заказов отображаются
        assert order_feed_page.is_total_orders_counter_visible()

    @allure.feature("Конструктор бургеров")
    @allure.story("Детали ингредиентов")
    @allure.title("Проверка открытия модального окна с деталями ингредиента")
    def test_ingredient_modal_open(self, login):
        # Проверяем открытие модального окна при клике на ингредиент
        login.click_ingredient()
        assert login.is_modal_visible()

    @allure.feature("Конструктор бургеров")
    @allure.story("Детали ингредиентов")
    @allure.title("Проверка закрытия модального окна")
    def test_ingredient_modal_close(self, login):
        # Проверяем закрытие модального окна
        login.click_ingredient()
        login.wait_for_modal_visible()
        login.close_modal()
        
        # Ожидаем исчезновение модального окна
        assert login.wait_for_modal_invisible()

    @allure.feature("Конструктор бургеров")
    @allure.story("Счетчики ингредиентов")
    @allure.title("Проверка увеличения счетчика ингредиента")
    def test_ingredient_counter_increase(self, login):
        # Проверяем увеличение счетчика при добавлении ингредиента
        initial_count = login.get_ingredient_counter()
        
        # Добавляем ингредиент в конструктор
        login.add_bun_to_constructor()
        
        # Ожидаем обновление счетчика
        assert login.wait_for_ingredient_counter_increase(initial_count)