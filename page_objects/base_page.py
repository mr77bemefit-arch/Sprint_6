from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from locators import *
from data import url
import pytest
import allure


class BasePage:

    @allure.step('Инициализация драйвера')   
    def __init__(self, driver):
        self._driver = driver
        self._wait = WebDriverWait(driver, 10)

    @allure.step('Открываем страницу {url}')
    def open_page(self, url):
        self._driver.get(url)

    @allure.step('Ищем элемент {locator}')
    def _find_element(self, locator):
        return self._wait.until(expected_conditions.presence_of_element_located(locator))
    
    @allure.step('Ищем кликабельный элемент {locator}')
    def _find_clickable_element(self, locator):
        return self._wait.until(expected_conditions.element_to_be_clickable(locator))
    
    @allure.step('Проверяем наличие элемента {locator}')
    def _is_element_present(self, locator, timeout=3):
        """
        Проверка наличия элемента
        """
        try:
            wait = WebDriverWait(self._driver, timeout)
            wait.until(expected_conditions.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @allure.step('Переключаемся на новую вкладку')    
    def _switch_to_new_tab(self, timeout=10):
        WebDriverWait(self._driver, timeout).until(lambda d: len(d.window_handles) > 1)
        self._driver.switch_to.window(self._driver.window_handles[1])

    @allure.step('Скролл до элемента {locator}')
    def _scroll_to_element(self, locator):
        element = self._driver.find_element(*locator)
        self._driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self._driver.execute_script("arguments[0].scrollIntoView();", element)
        return element

         

    