from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class DriverManager:  #Класс для управления браузером Chrome

    @staticmethod
    def get_chrome_driver():
        options = webdriver.ChromeOptions()

        options.add_argument('--start-maximized')# Открает на весь экран

        driver = webdriver.Chrome() #запуск браузера


        time.sleep(5) #задержка для надежности

        return driver