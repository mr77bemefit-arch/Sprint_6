from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest
import allure
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage
from locators import *


class TestOrderScooter:
    
    test_data = [
    {"name": "Маша", "second_name": "Петрова", "adress": "Прохорова, 35", "phone": "89998887766"},
    {"name": "Игорь", "second_name": "Птицын", "adress": "Ленина 20", "phone": "89998887777"}]

    @pytest.fixture
    def main_page(self, driver):
        return MainPage(driver)
     
    @allure.title("Кнопки Заказать")
    @pytest.mark.parametrize("order_button", [MainPageLocators.small_order_button, MainPageLocators.big_order_button])
    def test_enter_point_order(self, main_page, order_button):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*order_button).click()
        assert WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.name_field))
    
    @allure.title("Флоу заказа самоката")
    @pytest.mark.parametrize("order_info", test_data)
    def test_order_scooter(self, main_page, order_info):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.small_order_button).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.name_field))
        main_page.driver.find_element(*OrderPageLocators.name_field).send_keys(order_info["name"])
        main_page.driver.find_element(*OrderPageLocators.second_name_field).send_keys(order_info["second_name"])
        main_page.driver.find_element(*OrderPageLocators.adress_field).send_keys(order_info["adress"])
        main_page.driver.find_element(*OrderPageLocators.metro_station_field).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.metro_station_field_cherkizovo))
        main_page.driver.find_element(*OrderPageLocators.metro_station_field_cherkizovo).click()
        main_page.driver.find_element(*OrderPageLocators.phone_field).send_keys(order_info["phone"])
        main_page.driver.find_element(*OrderPageLocators.button_next).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.date_field))
        main_page.driver.find_element(*OrderPageLocators.date_field).click()
        main_page.driver.find_element(*OrderPageLocators.choose_date).click()
        main_page.driver.find_element(*OrderPageLocators.time_field).click()
        main_page.driver.find_element(*OrderPageLocators.time_field_two_days).click()
        main_page.driver.find_element(*OrderPageLocators.order_in_button).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.confirmation_message))
        main_page.driver.find_element(*OrderPageLocators.button_yes).click()
        success_order_text = WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.sucsessful_order_message))
        assert "Заказ оформлен" in success_order_text.text


    @allure.title("Лого Самокат")
    def test_click_logo_scooter(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.small_order_button).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(OrderPageLocators.name_field))
        main_page.driver.find_element(*MainPageLocators.logo_scooter).click()
        assert WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.small_order_button))

    @allure.title("Лого Яндекс")
    def test_click_logo_yandex(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.logo_yandex).click()
        WebDriverWait(main_page.driver, 10).until(lambda d: len(d.window_handles) > 1)
        main_page.driver.switch_to.window(main_page.driver.window_handles[1])
        WebDriverWait(main_page.driver, 10).until(lambda d: "dzen.ru" in d.current_url)
        assert "dzen.ru" in main_page.driver.current_url
        

