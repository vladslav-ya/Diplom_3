import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PersonalAccountPage(BasePage):
    home_text = [By.XPATH, f'.//h1[text()="Соберите бургер"]']
    login_button = [By.XPATH, f'.//button[text()="Войти"]']
    personal_acc_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Личный Кабинет"]']
    email_field = [By.XPATH, f'.//label[contains(@class, "placeholder") and text()="Email"]/following::input']
    password_field = [By.NAME, 'Пароль']
    order_history_link = [By.XPATH, f'.//a[contains(@class, "link") and text()="История заказов"]']
    active_order_history_link = [By.XPATH, f'.//a[contains(@class, "link_active") and text()="История заказов"]']
    logout_button = [By.XPATH, f'.//button[text()="Выход"]']

    @allure.step('Переход в личный кабинет')
    def click_personal_account(self):
        locator = self.personal_acc_link
        self.click(locator)

    @allure.step('Ввод текста "{text}" в поле "Email"')
    def type_text_in_email_field(self, text):
        locator = self.email_field
        self.send_keys(locator, text)

    @allure.step('Ввод текста "{text}" в поле "Пароль"')
    def type_text_in_password_field(self, text):
        locator = self.password_field
        self.send_keys(locator, text)

    @allure.step('Клик на кнопку "Войти"')
    def click_on_login_button(self):
        locator = self.login_button
        self.click(locator)

    @allure.step('Лог ин пользователя')
    def login(self, email, password):
        self.click_personal_account()
        self.type_text_in_email_field(email)
        self.type_text_in_password_field(password)
        self.click_on_login_button()
        locator = self.home_text
        self.wait_until_visible(locator)

    @allure.step('Клик на подраздел "История заказов"')
    def click_order_history_link(self):
        locator = self.order_history_link
        self.click(locator)

    @allure.step('Линка "История заказов" активна')
    def is_order_history_link_active(self) -> bool:
        locator = self.active_order_history_link
        return self.is_element_visible(locator)

    @allure.step('Клик на кнопку "Выход"')
    def click_on_logout_button(self):
        locator = self.logout_button
        self.click(locator)

    @allure.step('Кнопка "Войти" отображается')
    def is_login_button_visible(self) -> bool:
        locator = self.login_button
        return self.is_element_visible(locator)
