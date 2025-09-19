from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://stellarburgers.nomoreparties.site/"

    def find_element(self, locator, time=10):
        # Ожидаем появление элемента на странице
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Элемент не найден: {locator}"
        )

    def find_elements(self, locator, time=10):
        # Ожидаем появление всех элементов
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Элементы не найдены: {locator}"
        )

    def go_to_site(self):
        # Переходим на главную страницу
        return self.driver.get(self.base_url)

    def wait_for_element_visible(self, locator, time=10):
        # Ожидаем видимость элемента
        return WebDriverWait(self.driver, time).until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент не виден: {locator}"
        )

    def wait_for_element_clickable(self, locator, time=10):
        # Ожидаем кликабельность элемента
        return WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент не кликабелен: {locator}"
        )

    def click_element(self, locator):
        # Кликаем по элементу
        element = self.wait_for_element_clickable(locator)
        element.click()

    def input_text(self, locator, text):
        # Вводим текст в поле
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)