from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from locators import *
from data import url

class BasePage:
       
    def __init__(self, driver):
        self._driver = driver
        self._wait = WebDriverWait(driver, 10)

    def open_page(self, url):
        self._driver.get(url)

    def _find_element(self, locator):
        return self._wait.until(expected_conditions.presence_of_element_located(locator))
    
    def _find_clickable_element(self, locator):
        return self._wait.until(expected_conditions.element_to_be_clickable(locator))