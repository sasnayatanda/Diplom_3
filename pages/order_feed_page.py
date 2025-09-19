from selenium.webdriver.common.by import By
from .base_page import BasePage


class OrderFeedPage(BasePage):
    # Локаторы для ленты заказов
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_order_list')]//li[contains(@class, 'OrderFeed_order_number')]")
    ORDER_CARDS = (By.XPATH, "//div[contains(@class, 'OrderHistory_list_item')]")

    def get_total_orders_count(self):
        # Получаем количество заказов за все время
        element = self.find_element(self.TOTAL_ORDERS_COUNT)
        return int(element.text)

    def get_today_orders_count(self):
        # Получаем количество заказов за сегодня
        element = self.find_element(self.TODAY_ORDERS_COUNT)
        return int(element.text)

    def get_in_progress_orders(self):
        # Получаем заказы в работе
        elements = self.find_elements(self.IN_PROGRESS_ORDERS)
        return [element.text for element in elements if element.text]

    def get_order_numbers(self):
        # Получаем номера всех заказов
        elements = self.find_elements(self.ORDER_CARDS)
        return [element.text for element in elements if element.text]