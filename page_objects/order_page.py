from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import OrderPageLocators


class OrderPage:

    def __init__(self, driver):
        self.driver = driver

    def open_main_page(self):
        self.driver.get('https://seoserviceproviderindelhi.in.net/')

    def wait_for_load_main_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(MainPage.order_button))
