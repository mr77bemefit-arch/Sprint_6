from selenium import webdriver
from selenium.webdriver.common.by import By


class MainPageLocators:
    coockie_button = [By.ID, 'rcc-confirm-button']
    question_about_main_0 = [By.ID, 'accordion__heading-0']
    question_about_main_1 = [By.ID, 'accordion__heading-1']
    question_about_main_2 = [By.ID, 'accordion__heading-2']
    question_about_main_3 = [By.ID, 'accordion__heading-3']
    question_about_main_4 = [By.ID, 'accordion__heading-4']
    question_about_main_5 = [By.ID, 'accordion__heading-5']
    question_about_main_6 = [By.ID, 'accordion__heading-6']
    question_about_main_7 = [By.ID, 'accordion__heading-7']
    answer_about_main_0 = [By.ID, 'accordion__panel-0']
    answer_about_main_1 = [By.ID, 'accordion__panel-1']
    answer_about_main_2 = [By.ID, 'accordion__panel-2']
    answer_about_main_3 = [By.ID, 'accordion__panel-3']
    answer_about_main_4 = [By.ID, 'accordion__panel-4']
    answer_about_main_5 = [By.ID, 'accordion__panel-5']
    answer_about_main_6 = [By.ID, 'accordion__panel-6']
    answer_about_main_7 = [By.ID, 'accordion__panel-7']
    small_order_button = [By.CLASS_NAME, 'Button_Button__ra12g']
    big_order_button = (By.XPATH, "//div[contains(@class,'Home_FinishButton')]/button[normalize-space()='Заказать']")
    logo_yandex = [By.XPATH, './/img[@alt="Yandex"]']
    logo_scooter = [By.XPATH, './/img[@alt="Scooter"]']
    dzen_page = [By.XPATH, '//div[text()="Установить Яндекс Браузер?"]']

    @staticmethod
    def question_locator(question_id):
        return By.ID, question_id

    @staticmethod
    def answer_locator(answer_id):
        return By.ID, answer_id

class OrderPageLocators:
    name_field = [By.XPATH, '//input[@placeholder="* Имя"]']
    second_name_field = [By.XPATH, '//input[@placeholder="* Фамилия"]']
    adress_field = [By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]']
    metro_station_field = [By.XPATH, '//input[@placeholder="* Станция метро"]']
    metro_station_field_cherkizovo = [By.XPATH, '//li[@data-value="2"]']
    phone_field = [By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]']
    date_field = [By.XPATH, '//input[@placeholder="* Когда привезти самокат"]']
    choose_date_15 = (By.XPATH, "//div[contains(@class, 'react-datepicker__day') and text()='15']")
    time_field = [By.XPATH, '//div[text()="* Срок аренды"]']
    time_field_two_days = [By.XPATH, '//div[text()="двое суток"]']
    color_black_field = [By.XPATH, '//label[@for="black"]']
    color_black_grey = [By.XPATH, '//label[@for="grey"]']
    comment_field = [By.XPATH, '//input[@placeholder="Комментарий для курьера"]']
    button_next = [By.XPATH, '//button[text()="Далее"]'] 
    order_in_button = [By.XPATH, '//button[@class="Button_Button__ra12g Button_Middle__1CSJM"]']
    confirmation_message = [By.CLASS_NAME, 'Order_ModalHeader__3FDaJ']
    button_yes = [By.XPATH, '//button[text()="Да"]']
    sucsessful_order_message = [By.XPATH, '//div[text()="Заказ оформлен"]']

    
    
