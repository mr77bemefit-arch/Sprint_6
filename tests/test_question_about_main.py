from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest
import allure
from page_objects.main_page import MainPage
from locators import MainPageLocators
from data import *


class TestQuestionAboutMain:
        
    @allure.title("Вопросы о важном")
    @pytest.mark.parametrize("question_id, answer_id, expected_text", test_data1)
    def test_question_about_main(self, main_page, question_id, answer_id, expected_text):
        question_loc = MainPageLocators.question_locator(question_id)
        answer_loc = MainPageLocators.answer_locator(answer_id)
        main_page.open()
        answer_text = main_page.take_answer_text(question_loc, answer_loc)
        assert  answer_text == expected_text
   
