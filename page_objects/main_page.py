from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *



class MainPage:

    def __init__(self, driver):
        self.driver = driver

    def open_main_page(self):
        self.driver.get('https://qa-scooter.praktikum-services.ru/')

        