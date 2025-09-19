import pytest
import allure
import time


class TestOrderFeed:
    @allure.feature("Лента заказов")
    @allure.story("Счетчики заказов")
    @allure.title("Проверка увеличения счетчика 'Выполнено за всё время'")
    def test_total_orders_counter_increase(self, main_page, order_feed_page):
        # Получаем начальное значение счетчика
        main_page.click_order_feed()
        initial_total = order_feed_page.get_total_orders_count()
        
        # Возвращаемся и создаем заказ
        main_page.click_constructor()
        main_page.add_bun_to_constructor()
        main_page.add_sauce_to_constructor()
        main_page.add_filling_to_constructor()
        main_page.create_order()
        
        # Проверяем создание заказа
        assert main_page.is_order_created()
        order_number = main_page.get_order_number()
        
        # Закрываем модальное окно и проверяем счетчик
        main_page.close_modal()
        main_page.click_order_feed()
        
        # Ждем обновления счетчика
        time.sleep(3)
        new_total = order_feed_page.get_total_orders_count()
        
        assert new_total > initial_total
        allure.attach(main_page.driver.get_screenshot_as_png(), name="total_orders_counter", attachment_type=allure.attachment_type.PNG)

    @allure.feature("Лента заказов")
    @allure.story("Счетчики заказов")
    @allure.title("Проверка увеличения счетчика 'Выполнено за сегодня'")
    def test_today_orders_counter_increase(self, main_page, order_feed_page):
        # Получаем начальное значение счетчика
        main_page.click_order_feed()
        initial_today = order_feed_page.get_today_orders_count()
        
        # Возвращаемся и создаем заказ
        main_page.click_constructor()
        main_page.add_bun_to_constructor()
        main_page.add_sauce_to_constructor()
        main_page.create_order()
        
        # Проверяем создание заказа
        assert main_page.is_order_created()
        main_page.close_modal()
        main_page.click_order_feed()
        
        # Ждем обновления счетчика
        time.sleep(3)
        new_today = order_feed_page.get_today_orders_count()
        
        assert new_today > initial_today
        allure.attach(main_page.driver.get_screenshot_as_png(), name="today_orders_counter", attachment_type=allure.attachment_type.PNG)

    @allure.feature("Лента заказов")
    @allure.story("Заказы в работе")
    @allure.title("Проверка отображения заказа в разделе 'В работе'")
    def test_order_in_progress_section(self, main_page, order_feed_page):
        # Создаем заказ
        main_page.add_bun_to_constructor()
        main_page.add_filling_to_constructor()
        main_page.create_order()
        
        # Получаем номер заказа
        assert main_page.is_order_created()
        order_number_text = main_page.get_order_number()
        order_number = order_number_text.split()[-1]  # Извлекаем номер из текста
        
        # Закрываем модальное окно и переходим в ленту заказов
        main_page.close_modal()
        main_page.click_order_feed()
        
        # Ждем появления заказа в работе
        time.sleep(5)
        in_progress_orders = order_feed_page.get_in_progress_orders()
        
        # Проверяем, что номер заказа есть в разделе "В работе"
        assert any(order_number in order for order in in_progress_orders)
        allure.attach(main_page.driver.get_screenshot_as_png(), name="order_in_progress", attachment_type=allure.attachment_type.PNG)