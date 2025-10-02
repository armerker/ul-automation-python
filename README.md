# UI Automation Project

## Тест-кейсы

### Позитивный тест-кейс: Успешное заполнение формы

**ID:** TC001_POSITIVE  
**Приоритет:** High  
**Предусловия:**
1. Браузер открыт
2. Перейти на страницу https://practice-automation.com/form-fields/

**Шаги:**
1. Заполнить поле Name значением "John Doe"
2. Заполнить поле Password значением "securePassword123"
3. В списке "What is your favorite drink?" выбрать "Milk" и "Coffee"
4. В списке "What is your favorite color?" выбрать "Yellow"
5. В поле "Do you like automation?" выбрать "Yes"
6. Заполнить поле Email значением "name@example.com"
7. В поле Message автоматически записать количество инструментов и инструмент с наибольшим количеством символов
8. Нажать кнопку "Submit"

**Ожидаемый результат:**
- Появляется алерт с текстом "Message received!"

### Негативный тест-кейс: Отправка пустой формы

**ID:** TC002_NEGATIVE  
**Приоритет:** Medium  
**Предусловия:**
1. Браузер открыт  
2. Перейти на страницу https://practice-automation.com/form-fields/

**Шаги:**
1. Не заполнять никакие поля формы
2. Нажать кнопку "Submit"

**Ожидаемый результат:**
- Алерт с текстом "Message received!" НЕ появляется

## Установка и запуск

1. Установите зависимости:
pip install -r requirements.txt
2. Запустите тесты:
pytest --alluredir=allure-results
3. Просмотрите отчет:
allure serve allure-results
