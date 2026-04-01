from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from page_objects.base_page import BasePage
from locators import *
from data import url



class MainPage(BasePage):

    def open(self):
        self.open_page(url)
        return self
    
    def take_answer_text(self, question, answer):
        self._find_clickable_element(MainPageLocators.coockie_button).click()
        self._find_clickable_element(question).click()
        self._find_element(question)
        #WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_0))
        return self._find_element(answer).text
        

        