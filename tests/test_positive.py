import pytest
import allure
from pages.form_fields_page import FormFieldsPage


@allure.epic("Тесты формы")
@allure.feature("Позитивные тесты")
class TestFormFieldsPositive:
    """Позитивные тесты - заполняем форму правильно"""

    @allure.severity(allure.severity_level.CRITICAL)  # Критическая важность
    @allure.story("Успешное заполнение формы")
    @allure.title("Тест успешного заполнения всех полей формы")
    def test_successful_form_submission(self, form_page: FormFieldsPage):
        """Заполнение всех полей формы корректными данными"""  # Проверка успешной отправки
        # Заполнение всех полей формы
        form_page.fill_all_fields(
            name="John Doe",  # Имя
            password="securePassword123",  # Пароль
            email="name@example.com",  # Email
            likes_automation=True  # Выбор "Yes"
        ).click_submit()  # Нажать Submit

        alert_text = form_page.get_alert_text()  # Получить текст алерта

        # Проверка текста алерта
        assert alert_text == "Message received!", f"Ожидался алерт 'Message received!', но получен: '{alert_text}'"

