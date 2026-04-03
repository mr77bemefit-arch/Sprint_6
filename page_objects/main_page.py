from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from page_objects.base_page import BasePage
from locators import *
from data import url
import pytest
import allure


class MainPage(BasePage):

    @allure.step('Открываем страницу')
    def open(self):
        self.open_page(url)
        return self
    
    @allure.step('Получаем ответ на вопрос')
    def take_answer_text(self, question, answer):
        self._find_clickable_element(MainPageLocators.coockie_button).click()
        self._find_clickable_element(question).click()
        self._find_element(question)
        return self._find_element(answer).text
    
    @allure.step('Кликаем на кнопку Заказать')
    def click_order_point(self, order_button):
        self._find_clickable_element(MainPageLocators.coockie_button).click()
        self._scroll_to_element(order_button)
        self._find_clickable_element(order_button).click()
        return self

    @allure.step('Проверяем наличие элемента {locator}')
    def is_element_displayed(self, locator):
        return self._is_element_present(locator)
        
    

   
        