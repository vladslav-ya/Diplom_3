import allure

from data import TEST_EMAIL, TEST_PASSWORD
from pages.recovery_password_page import RecoveryPasswordPage


class TestPasswordRecovery:

    @allure.title('Проверка восстановления пароля по кнопке')
    @allure.description('Переход в раздел восстановления пароля и проверка работы кнопки')
    def test_recovery_password_by_button(self, driver):
        page = RecoveryPasswordPage(driver)

        page.goto_recovery()
        page.type_text_in_email_field(TEST_EMAIL)
        page.click_on_recovery_button()

        assert page.is_input_code_field_visible, 'Поле "Введите код из письма" не отображается'

    @allure.title('Проверка поля "Пароль"')
    @allure.description('Проверка поля "Пароль" при восстановлении')
    def test_password_field(self, driver):
        page = RecoveryPasswordPage(driver)

        page.goto_recovery()
        page.type_text_in_email_field(TEST_EMAIL)
        page.click_on_recovery_button()

        page.type_text_in_new_password_field(TEST_PASSWORD)
        page.click_see_password()

        assert page.is_field_password_active, 'Поле "Пароль" не активно'

