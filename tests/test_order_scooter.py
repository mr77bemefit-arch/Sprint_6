from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest
import allure
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage
from locators import *
from data import *


class TestOrderScooter:
        
    @allure.title("Кнопки Заказать")
    @pytest.mark.parametrize("order_button", [MainPageLocators.small_order_button, MainPageLocators.big_order_button])
    def test_enter_point_order(self, main_page, order_button):
        main_page.open()
        main_page.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button)
        main_page.click_order_point(order_button)
        locator = OrderPageLocators.name_field
        assert main_page.is_element_displayed(locator)
    
    @allure.title("Флоу заказа самоката")
    @pytest.mark.parametrize("order_info", test_data)
    def test_order_scooter(self, main_page, order_info):
        main_page.open()
        main_page.click_order_point(MainPageLocators.small_order_button)
        locator = OrderPageLocators.name_field
        main_page.is_element_displayed(locator)
        main_page._find_clickable_element(OrderPageLocators.name_field).send_keys(order_info["name"])
        main_page._find_clickable_element(OrderPageLocators.second_name_field).send_keys(order_info["second_name"])
        main_page._find_clickable_element(OrderPageLocators.adress_field).send_keys(order_info["adress"])
        main_page._find_clickable_element(OrderPageLocators.metro_station_field).click()
        main_page.is_element_displayed(OrderPageLocators.metro_station_field_cherkizovo)
        main_page._find_clickable_element(OrderPageLocators.metro_station_field_cherkizovo).click()
        main_page._find_clickable_element(OrderPageLocators.phone_field).send_keys(order_info["phone"])
        main_page._find_clickable_element(OrderPageLocators.button_next).click()
        main_page.is_element_displayed(OrderPageLocators.date_field)
        main_page._find_clickable_element(OrderPageLocators.date_field).click()
        main_page._find_clickable_element(OrderPageLocators.choose_date).click()
        main_page._find_clickable_element(OrderPageLocators.time_field).click()
        main_page._find_clickable_element(OrderPageLocators.time_field_two_days).click()
        main_page._find_clickable_element(OrderPageLocators.order_in_button).click()
        main_page.is_element_displayed(OrderPageLocators.confirmation_message)
        main_page._find_clickable_element(OrderPageLocators.button_yes).click()
        assert main_page.is_element_displayed(OrderPageLocators.sucsessful_order_message)


    @allure.title("Лого Самокат")
    def test_click_logo_scooter(self, main_page):
        main_page.open()
        main_page._find_clickable_element(MainPageLocators.small_order_button).click()
        main_page.is_element_displayed(OrderPageLocators.name_field)
        main_page._find_clickable_element(MainPageLocators.logo_scooter).click()
        main_page.is_element_displayed(MainPageLocators.small_order_button)

    @allure.title("Лого Яндекс")
    def test_click_logo_yandex(self, main_page):
        main_page.open()
        main_page._find_clickable_element(MainPageLocators.logo_yandex).click()
        main_page._switch_to_new_tab()
        assert main_page.is_element_displayed(MainPageLocators.dzen_page)
        

