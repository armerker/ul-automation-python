from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import allure
import time


class FormFieldsPage(BasePage):

    # Локаторы элементов
    NAME_FIELD = (By.ID, "name-input")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[type='password']")
    MILK_CHECKBOX = (By.ID, "drink2")
    COFFEE_CHECKBOX = (By.ID, "drink3")
    YELLOW_RADIO = (By.ID, "color3")
    AUTOMATION_SELECT = (By.ID, "automation")
    EMAIL_FIELD = (By.ID, "email")
    MESSAGE_FIELD = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit-btn")
    AUTOMATION_TOOLS_ITEMS = (By.XPATH, "//label[contains(text(), 'Automation tools')]/following-sibling::ul/li")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://practice-automation.com/form-fields/"

    def open(self):  # Открыть страницу
        self.driver.get(self.url)
        return self

    def is_page_loaded(self):  # Проверить загрузку
        return self.is_element_visible(self.NAME_FIELD)

    def enter_name(self, name):  # Ввести имя
        self.enter_text(self.NAME_FIELD, name)
        return self

    def enter_password(self, password):  # Ввести пароль
        self.enter_text(self.PASSWORD_FIELD, password)
        return self

    def select_favorite_drinks(self):  # Выбрать напитки
        milk = self.wait.until(EC.element_to_be_clickable(self.MILK_CHECKBOX))
        if not milk.is_selected():
            milk.click()

        coffee = self.wait.until(EC.element_to_be_clickable(self.COFFEE_CHECKBOX))
        if not coffee.is_selected():
            coffee.click()
        return self

    def select_favorite_color(self):  # Выбрать цвет
        self.click_element(self.YELLOW_RADIO)
        return self

    def select_automation_preference(self, likes_automation=True):  # Выбрать отношение
        select_element = self.wait.until(EC.visibility_of_element_located(self.AUTOMATION_SELECT))
        select = Select(select_element)

        if likes_automation:
            select.select_by_value("yes")
        else:
            select.select_by_value("no")
        return self

    def enter_email(self, email):  # Ввести email
        self.enter_text(self.EMAIL_FIELD, email)
        return self

    def enter_message(self, text):  # Ввести сообщение
        self.enter_text(self.MESSAGE_FIELD, text)
        return self

    def get_automation_tools_info(self):  # Получить информацию
        tools_elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.AUTOMATION_TOOLS_ITEMS)
        )

        tool_count = len(tools_elements)
        longest_tool = ""

        for tool_element in tools_elements:
            tool_text = tool_element.text
            if len(tool_text) > len(longest_tool):
                longest_tool = tool_text

        return tool_count, longest_tool

    def enter_message_with_tools_info(self):  # Заполнить поле информацией
        tool_count, longest_tool = self.get_automation_tools_info()
        message = f"Number of automation tools: {tool_count}. Tool with most characters: {longest_tool}"
        self.enter_text(self.MESSAGE_FIELD, message)
        return self

    def click_submit(self):  # Нажать кнопку Submit
        self.click_element(self.SUBMIT_BUTTON)
        return self

    def fill_all_fields(self, name, password, email, likes_automation=True):  # Заполнить все поля
        return (self.enter_name(name)
                .enter_password(password)
                .select_favorite_drinks()
                .select_favorite_color()
                .select_automation_preference(likes_automation)
                .enter_email(email)
                .enter_message_with_tools_info())

    def get_alert_text(self):  # Получить текст алерта
        try:
            WebDriverWait(self.driver, 10).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            alert_text = alert.text
            alert.accept()
            return alert_text
        except Exception as e:
            allure.attach(f"Alert error: {str(e)}", name="alert_error",
                          attachment_type=allure.attachment_type.TEXT)
            return None