import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderFeed(BasePage):
    personal_acc_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Личный Кабинет"]']
    email_field = [By.XPATH, f'.//label[contains(@class, "placeholder") and text()="Email"]/following::input']
    password_field = [By.NAME, 'Пароль']
    login_button = [By.XPATH, f'.//button[text()="Войти"]']
    home_header_text = [By.XPATH, f'.//h1[text()="Соберите бургер"]']
    ingredient_order = lambda _, name: [By.XPATH, f'.//p[contains(@class, "BurgerIngredient") and text()="{name}"]']
    burger_list_container = [By.XPATH, f'.//span[contains(@class, "listContainer")]']
    create_order_button = [By.XPATH, f'.//button[text()="Оформить заказ"]']
    load_order_mod = [By.XPATH, f'.//div[contains(@class, "modal_opened")]']
    cross_modal_button = [By.XPATH, f'.//button[contains(@class, "modal__close")]']
    order_history_link = [By.XPATH, f'.//a[contains(@class, "link") and text()="История заказов"]']
    order_in_history = lambda _, name: [By.XPATH, f'.//a[contains(@class, "OrderHistory_link")]/h2[text()="{name}"]']
    history_modal_order = lambda _, name: [By.XPATH, f'.//div[contains(@class, "Modal")]/h2[text()="{name}"]']
    constructor_section_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Конструктор"]']
    order_section_link = [By.XPATH, f'.//p[contains(@class, "header") and text()="Лента Заказов"]']
    total_order = [By.XPATH, f'.//div/p[text()="Выполнено за все время:"]/following::p[contains(@class, "OrderFeed_number")]']
    total_today_order = [By.XPATH, f'.//div/p[text()="Выполнено за сегодня:"]/following::p[contains(@class, "OrderFeed_number")]']
    number_modal_order = [By.XPATH, f'.//div[contains(@class, "Modal_modal")]/h2']
    in_progress_number_order = [By.XPATH, f'.//ul[contains(@class, "ListReady")]/li[contains(@class, "type_digits")]']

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

    @allure.step('Перенос ингредиента "{name}" в конструктор')
    def drag_and_drop_ingredient(self, name):
        source = self.ingredient_order(name)
        target = self.burger_list_container
        self.drag_and_drop(source, target)

    @allure.step('Клик на кнопку "Оформить заказ"')
    def click_on_create_order_button(self):
        locator = self.create_order_button
        self.click(locator)

    @allure.step('Ожидание загрузки заказа')
    def wait_order_load(self):
        locator = self.load_order_mod
        self.wait_until_invisible(locator)

    @allure.step('Клик на крестик в модальном окне')
    def click_on_cross_modal(self):
        locator = self.cross_modal_button
        self.click(locator)

    @allure.step('Клик на подраздел "История заказов"')
    def click_order_history_link(self):
        locator = self.order_history_link
        self.click(locator)

    @allure.step('Клик на заказ {name} в "История заказов"')
    def click_order_in_history(self, name):
        locator = self.order_in_history(name)
        self.click(locator)

    @allure.step('Модальное окно заказа в истории заказов отображается')
    def is_modal_order_in_history_visible(self, name):
        locator = self.history_modal_order(name)
        return self.is_element_visible(locator)

    @allure.step('Клик на раздел "Лента Заказов"')
    def click_order_feed_section(self):
        locator = self.order_section_link
        self.click(locator)

    @allure.step('Заказ отображается')
    def is_order_visible(self, name):
        locator = self.order_in_history(name)
        return self.is_element_visible(locator)

    @allure.step('Получение кол-ва "Выполнено за все время:"')
    def get_total_count(self):
        locator = self.total_order
        return self.get_text(locator)

    @allure.step('Получение кол-ва "Выполнено за сегодня:"')
    def get_total_count_today(self):
        locator = self.total_order
        return self.get_text(locator)

    @allure.step('Клик на раздел "Конструктор"')
    def click_constructor_section(self):
        locator = self.constructor_section_link
        self.click(locator)

    @allure.step('Получение номера заказа оформлении')
    def get_number_modal_order(self):
        locator = self.number_modal_order
        return self.get_text(locator)

    @allure.step('Получение номера заказа "В работе"')
    def get_in_progress_number_order(self):
        locator = self.in_progress_number_order
        return self.get_text(locator)
