import allure

from pages.personal_account_page import PersonalAccountPage


class TestPersonalAccount:

    @allure.title('Переход в раздел "История заказов" через личный кабинет')
    @allure.description('Проверка перехода в раздел "История заказов"')
    def test_order_history_by_personal_account(self, driver, register_new_user_and_return_credentials):
        page = PersonalAccountPage(driver)
        password, email, _ = register_new_user_and_return_credentials

        page.login(email=email, password=password)
        page.click_personal_account()
        page.click_order_history_link()

        assert page.is_order_history_link_active() is True, 'Переход в подраздел "История заказов" не произошел'

    @allure.title('Проверка логаута через личный кабинет')
    @allure.description('Проверка логаута')
    def test_logout_by_personal_account(self, driver, register_new_user_and_return_credentials):
        page = PersonalAccountPage(driver)
        password, email, _ = register_new_user_and_return_credentials

        page.login(email=email, password=password)
        page.click_personal_account()
        page.click_on_logout_button()

        assert page.is_login_button_visible() is True, 'Логаут не произошел'
