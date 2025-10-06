import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    order_section_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Лента Заказов"]']
    constructor_section_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Конструктор"]']
    order_header_text = [By.XPATH, f'.//h1[text()="Лента заказов"]']
    home_header_text = [By.XPATH, f'.//h1[text()="Соберите бургер"]']
    ingredient_order = lambda _, name: [By.XPATH, f'.//p[contains(@class, "BurgerIngredient") and text()="{name}"]']
    modal_ingredient = lambda _, name: [By.XPATH, f'.//div[contains(@class, "Modal")]/div/p[text()="{name}"]']
    cross_modal_button = [By.XPATH, f'.//button[contains(@class, "modal__close")]']
    burger_list_container = [By.XPATH, f'.//span[contains(@class, "listContainer")]']
    ingredient_counter = lambda _, name, count: [By.XPATH, f'.//p[contains(@class, "BurgerIngredient") and text()="{name}"]/following::div/p[contains(@class, "counter") and text()="{count}"]']
    personal_acc_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Личный Кабинет"]']
    email_field = [By.XPATH, f'.//label[contains(@class, "placeholder") and text()="Email"]/following::input']
    password_field = [By.NAME, 'Пароль']
    login_button = [By.XPATH, f'.//button[text()="Войти"]']
    create_order_button = [By.XPATH, f'.//button[text()="Оформить заказ"]']
    modal_order = [By.XPATH, f'.//div[contains(@class, "Modal")]/p[text()="Ваш заказ начали готовить"]']

    @allure.step('Клик на раздел "Лента Заказов"')
    def click_order_section(self):
        locator = self.order_section_link
        self.click(locator)

    @allure.step('Клик на раздел "Конструктор"')
    def click_constructor_section(self):
        locator = self.constructor_section_link
        self.click(locator)

    @allure.step('Ожидание отображения "Лента заказов"')
    def wait_visible_order_section(self):
        locator = self.order_section_link
        self.wait_until_visible(locator)

    @allure.step('Заголовок "Соберите бургер" отображается')
    def is_burger_header_visible(self):
        locator = self.home_header_text
        return self.is_element_visible(locator)

    @allure.step('Клик на ингредиент "{name}"')
    def click_on_ingredient(self, name):
        locator = self.ingredient_order(name)
        self.click(locator)

    @allure.step('Модальное окно ингредиента "{name}" отображается')
    def is_modal_ingredient_visible(self, name):
        locator = self.modal_ingredient(name)
        return self.is_element_visible(locator)

    @allure.step('Модальное окно ингредиента "{name}" не отображается')
    def is_modal_ingredient_invisible(self, name):
        locator = self.modal_ingredient(name)
        return self.is_element_invisible(locator)

    @allure.step('Клик на крестик в модальном окне')
    def click_on_cross_modal(self):
        locator = self.cross_modal_button
        self.click(locator)

    @allure.step('Перенос ингредиента "{name}" в конструктор')
    def drag_and_drop_ingredient(self, name):
        source = self.ingredient_order(name)
        target = self.burger_list_container
        self.drag_and_drop(source, target)

    @allure.step('Каунтер ингредиента "{name}" равен "{count}"')
    def is_counter_ingredient_invisible(self, name, count):
        locator = self.ingredient_counter(name, count)
        return self.is_element_invisible(locator)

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
        locator = self.home_header_text
        self.wait_until_visible(locator)

    @allure.step('Клик на кнопку "Оформить заказ"')
    def click_on_create_order_button(self):
        locator = self.create_order_button
        self.click(locator)

    @allure.step('Модальное окно заказа отображается')
    def is_modal_order_visible(self):
        locator = self.modal_order
        return self.is_element_visible(locator)
