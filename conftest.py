import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
import allure


def pytest_addoption(parser):
    # Добавляем опцию выбора браузера
    parser.addoption("--browser", action="store", default="chrome", help="Выбор браузера: chrome или firefox")


@pytest.fixture(scope="function")
def driver(request):
    # Фикстура для создания драйвера
    browser = request.config.getoption("--browser")
    
    if browser == "chrome":
        options = Options()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(executable_path=ChromeDriverManager().install(), options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(executable_path=GeckoDriverManager().install(), options=options)
    else:
        raise ValueError(f"Браузер не поддерживается: {browser}")
    
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def login(driver):
    # Фикстура для авторизации
    from pages.main_page import MainPage
    from pages.login_page import LoginPage
    
    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    
    # Переходим на сайт и авторизуемся
    main_page.go_to_site()
    main_page.click_personal_account()
    login_page.login("atimopheya@gmail.com", "VWq-ZwV-FJ4-sdy")
    
    # Возвращаемся на главную страницу
    main_page.click_constructor()
    
    return main_page


@pytest.fixture(scope="function")
def main_page(driver, login):
    # Фикстура для главной страницы с авторизацией
    return login


@pytest.fixture(scope="function")
def order_feed_page(driver):
    # Фикстура для страницы ленты заказов
    from pages.order_feed_page import OrderFeedPage
    page = OrderFeedPage(driver)
    page.go_to_site()
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Хук для создания скриншотов при падении тестов
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        try:
            driver = item.funcargs['driver']
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")