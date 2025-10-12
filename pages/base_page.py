from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://stellarburgers.nomoreparties.site/"

    @allure.step("Найти элемент по локатору: {locator}")
    def find_element(self, locator, time=10):
        # Ожидаем появление элемента на странице
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_element_located(locator),
            message=f"Элемент не найден: {locator}"
        )

    @allure.step("Найти все элементы по локатору: {locator}")
    def find_elements(self, locator, time=10):
        # Ожидаем появление всех элементов
        return WebDriverWait(self.driver, time).until(
            EC.presence_of_all_elements_located(locator),
            message=f"Элементы не найдены: {locator}"
        )

    @allure.step("Перейти на сайт")
    def go_to_site(self):
        # Переходим на главную страницу
        return self.driver.get(self.base_url)

    @allure.step("Ожидать видимость элемента: {locator}")
    def wait_for_element_visible(self, locator, time=10):
        # Ожидаем видимость элемента
        return WebDriverWait(self.driver, time).until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент не виден: {locator}"
        )

    @allure.step("Ожидать кликабельность элемента: {locator}")
    def wait_for_element_clickable(self, locator, time=10):
        # Ожидаем кликабельность элемента
        return WebDriverWait(self.driver, time).until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент не кликабелен: {locator}"
        )

    @allure.step("Кликнуть по элементу: {locator}")
    def click_element(self, locator):
        # Кликаем по элементу
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def input_text(self, locator, text):
        # Вводим текст в поле
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Выполнить JavaScript-скрипт")
    def execute_script(self, script, *args):
        # Выполняем JavaScript-скрипт
        return self.driver.execute_script(script, *args)
    
    @allure.step("Ожидать исчезновение элемента: {locator}")
    def wait_for_element_invisible(self, locator, time=10):
        # Ожидаем исчезновение элемента
        return WebDriverWait(self.driver, time).until(
            EC.invisibility_of_element_located(locator),
            message=f"Элемент не исчез: {locator}"
        )

    @allure.step("Ожидать выполнение условия")
    def wait_for_condition(self, condition, time=10, message="Условие не выполнено"):
        # Ожидаем выполнение кастомного условия
        return WebDriverWait(self.driver, time).until(
            condition,
            message=message
        )

    @allure.step("Выполнить drag-and-drop из {source_locator} в {target_locator}")
    def drag_and_drop(self, source_locator, target_locator):
        # Реализация drag and drop через JavaScript
        source_element = self.find_element(source_locator)
        target_element = self.find_element(target_locator)
        
        self.execute_script("""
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