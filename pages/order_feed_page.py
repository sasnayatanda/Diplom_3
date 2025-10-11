from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OrderFeedPage(BasePage):
    # Локаторы для ленты заказов
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_order_list')]//li[contains(@class, 'OrderFeed_order_number')]")
    ORDER_CARDS = (By.XPATH, "//div[contains(@class, 'OrderHistory_list_item')]")

    @allure.step("Получить количество заказов за все время")
    def get_total_orders_count(self):
        # Получаем количество заказов за все время
        element = self.find_element(self.TOTAL_ORDERS_COUNT)
        return int(element.text)

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        # Получаем количество заказов за сегодня
        element = self.find_element(self.TODAY_ORDERS_COUNT)
        return int(element.text)

    @allure.step("Получить заказы в работе")
    def get_in_progress_orders(self):
        # Получаем заказы в работе
        elements = self.find_elements(self.IN_PROGRESS_ORDERS)
        return [element.text for element in elements if element.text]

    @allure.step("Получить номера всех заказов")
    def get_order_numbers(self):
        # Получаем номера всех заказов
        elements = self.find_elements(self.ORDER_CARDS)
        return [element.text for element in elements if element.text]
    
    @allure.step("Проверить видимость счетчика заказов за все время")
    def is_total_orders_counter_visible(self):
        # Проверяем видимость счетчика заказов за все время
        try:
            self.wait_for_element_visible(self.TOTAL_ORDERS_COUNT, 5)
            return True
        except:
            return False
        
    @allure.step("Ожидать увеличение счетчика заказов за все время")
    def wait_for_total_orders_increase(self, initial_count, time=10):
        # Ожидаем увеличение счетчика заказов за все время
        try:
            WebDriverWait(self.driver, time).until(
                lambda driver: self.get_total_orders_count() > initial_count,
                message="Счетчик заказов за все время не увеличился"
            )
            return True
        except:
            return False

    @allure.step("Ожидать увеличение счетчика заказов за сегодня")
    def wait_for_today_orders_increase(self, initial_count, time=10):
        # Ожидаем увеличение счетчика заказов за сегодня
        try:
            WebDriverWait(self.driver, time).until(
                lambda driver: self.get_today_orders_count() > initial_count,
                message="Счетчик заказов за сегодня не увеличился"
            )
            return True
        except:
            return False

    @allure.step("Ожидать появление заказа в разделе 'В работе'")
    def wait_for_order_in_progress(self, order_number, time=10):
        # Ожидаем появление заказа в разделе 'В работе'
        try:
            WebDriverWait(self.driver, time).until(
                lambda driver: any(order_number in order for order in self.get_in_progress_orders()),
                message=f"Заказ {order_number} не появился в разделе 'В работе'"
            )
            return True
        except:
            return False