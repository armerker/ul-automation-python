import pytest
import allure
from pages.form_fields_page import FormFieldsPage


@allure.epic("Тесты формы")
@allure.feature("Негативные тесты")
class TestFormFieldsNegative:
    """Негативные тесты - заполняем форму с ошибками"""

    @allure.severity(allure.severity_level.CRITICAL)  # Критическая важность
    @allure.story("Отправка пустой формы")
    @allure.title("Тест отправки формы без заполнения полей")
    def test_empty_form_submission(self, form_page: FormFieldsPage):
        """Отправка формы без заполнения обязательных полей"""  # Проверка пустой формы
        form_page.click_submit()  # Нажать Submit без заполнения

        alert_text = form_page.get_alert_text()  # Получить текст алерта

        # Проверка что успешного сообщения нет
        assert alert_text != "Message received!", "Не ожидалось сообщение 'Message received!' для пустой формы"