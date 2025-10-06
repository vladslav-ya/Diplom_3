import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RecoveryPasswordPage(BasePage):
    personal_acc_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Личный Кабинет"]']
    rec_pass_link = [By.XPATH, f'.//a[text()="Восстановить пароль"]']
    email_field = [By.XPATH, f'.//label[contains(@class, "placeholder") and text()="Email"]/following::input']
    recovery_button = [By.XPATH, f'.//button[text()="Восстановить"]']
    input_code_field = [By.XPATH, f'.//label[contains(@class, "placeholder") and text()="Введите код из письма"]/following::input']
    eye_button = [By.XPATH, f'.//div[contains(@class, "type_password")]/div[contains(@class, "icon-action")]']
    inactive_password_field = [By.NAME, 'Введите новый пароль']
    active_password_field = [By.XPATH, f'.//div[contains(@class, "input_status_active")/label[contains(@class, "placeholder-focused") and text()="Пароль")']

    @allure.step('Переход в раздел восстановления пароля')
    def goto_recovery(self):
        pers_acc_locator = self.personal_acc_link
        self.click(pers_acc_locator)
        rec_locator = self.rec_pass_link
        self.click(rec_locator)

    @allure.step('Ввод текста "{text}" в поле "Email"')
    def type_text_in_email_field(self, text):
        locator = self.email_field
        self.send_keys(locator, text)

    @allure.step('Клик на кнопку "Восстановить"')
    def click_on_recovery_button(self):
        locator = self.recovery_button
        self.click(locator)

    @allure.step('Поле "Введите код из письма" отображается')
    def is_input_code_field_visible(self):
        locator = self.input_code_field
        return self.is_element_visible(locator)

    @allure.step('Ввод текста "{text}" в поле "Новый пароль"')
    def type_text_in_new_password_field(self, text):
        locator = self.inactive_password_field
        self.send_keys(locator, text)

    @allure.step('Клик "Показать пароль"')
    def click_see_password(self):
        locator = self.eye_button
        self.click(locator)

    @allure.step('Поле "Пароль" активно')
    def is_field_password_active(self):
        locator = self.active_password_field
        return self.is_element_visible(locator)
