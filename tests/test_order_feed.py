import pytest
import allure


class TestOrderFeed:
    @allure.feature("Лента заказов")
    @allure.story("Счетчики заказов")
    @allure.title("Проверка увеличения счетчика 'Выполнено за всё время'")
    def test_total_orders_counter_increase(self, login, order_feed_page):
        # Получаем начальное значение счетчика
        login.click_order_feed()
        initial_total = order_feed_page.get_total_orders_count()
        
        # Возвращаемся и создаем заказ
        login.click_constructor()
        login.add_bun_to_constructor()
        login.add_sauce_to_constructor()
        login.add_filling_to_constructor()
        login.create_order()
        
        # Проверяем создание заказа
        assert login.is_order_created()
        
        # Закрываем модальное окно и проверяем счетчик
        login.close_modal()
        login.click_order_feed()
        
        # Ожидаем обновление счетчика
        assert order_feed_page.wait_for_total_orders_increase(initial_total)

    @allure.feature("Лента заказов")
    @allure.story("Счетчики заказов")
    @allure.title("Проверка увеличения счетчика 'Выполнено за сегодня'")
    def test_today_orders_counter_increase(self, login, order_feed_page):
        # Получаем начальное значение счетчика
        login.click_order_feed()
        initial_today = order_feed_page.get_today_orders_count()
        
        # Возвращаемся и создаем заказ
        login.click_constructor()
        login.add_bun_to_constructor()
        login.add_sauce_to_constructor()
        login.create_order()
        
        # Проверяем создание заказа
        assert login.is_order_created()
        login.close_modal()
        login.click_order_feed()
        
        # Ожидаем обновление счетчика
        assert order_feed_page.wait_for_today_orders_increase(initial_today)

    @allure.feature("Лента заказов")
    @allure.story("Заказы в работе")
    @allure.title("Проверка отображения заказа в разделе 'В работе'")
    def test_order_in_progress_section(self, login, order_feed_page):
        # Создаем заказ
        login.add_bun_to_constructor()
        login.add_filling_to_constructor()
        login.create_order()
        
        # Получаем номер заказа
        assert login.is_order_created()
        order_number_text = login.get_order_number()
        order_number = order_number_text.split()[-1]  # Извлекаем номер из текста
        
        # Закрываем модальное окно и переходим в ленту заказов
        login.close_modal()
        login.click_order_feed()
        
        # Ожидаем появление заказа в работе
        assert order_feed_page.wait_for_order_in_progress(order_number)