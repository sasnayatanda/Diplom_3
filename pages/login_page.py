from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    # Локаторы для страницы логина
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    
    def login(self, email, password):
        # Выполняем вход в аккаунт
        self.input_text(self.EMAIL_INPUT, email)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)