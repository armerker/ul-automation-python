from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure
import time


class BasePage:      # всех страниц


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # создаем задержку до 10 секунд

    def is_element_visible(self, locator):  # проверка на видимость
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            return False

    def click_element(self, locator):  # кликает на текст
        self.driver.execute_script("window.scrollTo(0, 600);")
        time.sleep(2)


        element = self.wait.until(EC.element_to_be_clickable(locator))   # Находим элемент


        self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text):    # для набора текста
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def take_screenshot(self, name):    #создание скриншота
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG
        )

    def scroll_to_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(1)