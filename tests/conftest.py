from pages.form_fields_page import FormFieldsPage
import pytest
from utils.driver_manager import DriverManager
import allure
import os
import shutil



@pytest.fixture(scope="function")
def driver():
   # Создание браузера
    driver = DriverManager.get_chrome_driver()
    yield driver
    # Скриншот при падении теста
    if hasattr(pytest, "_test_failed") and pytest._test_failed:
        try:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(
                screenshot,
                name="final_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Ошибка скриншота: {e}")
    driver.quit()


@pytest.fixture(scope="function")
def form_page(driver):
  # Инициализация страницы
    page = FormFieldsPage(driver)
    page.open()
    assert page.is_page_loaded(), "Страница не загрузилась"
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
  # Хук для скриншотов
    outcome = yield
    report = outcome.get_result()

    # Флаг для фикстуры driver
    if report.when == "call":
        pytest._test_failed = report.failed

    if report.when == "call" and report.failed:
        try:
            # Получение драйвера
            driver = None
            if 'driver' in item.funcargs:
                driver = item.funcargs['driver']
            elif 'form_page' in item.funcargs:
                driver = item.funcargs['form_page'].driver

            if driver:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            print(f"Ошибка скриншота: {e}")
def pytest_sessionstart(session):
    """Очистка allure-results перед запуском тестов"""
    allure_dir = "allure-results"
    if os.path.exists(allure_dir):
        shutil.rmtree(allure_dir)
    os.makedirs(allure_dir)