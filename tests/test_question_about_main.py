from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest
import allure
from page_objects.main_page import MainPage
from locators import MainPageLocators


class TestQuestionAboutMain:
    
    @pytest.fixture
    def main_page(self, driver):
        return MainPage(driver)
    
    @allure.title("Вопрос о важном 1")
    def test_question_about_main_0(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_0).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_0))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_0).text
        assert answer_text == 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'
   
    @allure.title("Вопрос о важном 2")
    def test_question_about_main_1(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_1).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_1))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_1).text
        assert answer_text == 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'

    @allure.title("Вопрос о важном 3")
    def test_question_about_main_2(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_2).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_2))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_2).text
        assert answer_text == 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'

    @allure.title("Вопрос о важном 4")
    def test_question_about_main_3(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_3).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_3))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_3).text
        assert answer_text == 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'

    @allure.title("Вопрос о важном 5")
    def test_question_about_main_4(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_4).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_4))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_4).text
        assert answer_text == 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'

    @allure.title("Вопрос о важном 6")
    def test_question_about_main_5(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_5).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_5))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_5).text
        assert answer_text == 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'

    @allure.title("Вопрос о важном 7")
    def test_question_about_main_6(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_6).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_6))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_6).text
        assert answer_text == 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'
    
    @allure.title("Вопрос о важном 8")
    def test_question_about_main_7(self, main_page):
        main_page.open_main_page()
        main_page.driver.find_element(*MainPageLocators.coockie_button).click()
        main_page.driver.find_element(*MainPageLocators.question_about_main_7).click()
        WebDriverWait(main_page.driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.answer_about_main_7))
        answer_text = main_page.driver.find_element(*MainPageLocators.answer_about_main_7).text
        assert answer_text == 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'