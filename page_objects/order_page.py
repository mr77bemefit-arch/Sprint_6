from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from page_objects.base_page import BasePage
from locators import *
from data import url
import pytest
import allure


class OrderPage(BasePage):

    @allure.step('Открываем страницу')
    def open(self):
        self.open_page(url)
        return self
    
    @allure.step('Проверяем наличие элемента {locator}')
    def is_element_displayed(self, locator):
        return self._is_element_present(locator)
    
    