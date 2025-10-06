import allure

from pages.home_page import HomePage
from data import INGREDIENT_NAME, BURGER_INGREDIENTS


class TestBasicFunctionality:

    @allure.title('Переход по разделам на домашней странице')
    @allure.description('Проверка перехода по разделам')
    def test_transition_between_sections(self, driver):
        page = HomePage(driver)

        page.click_order_section()
        page.wait_visible_order_section()
        page.click_constructor_section()

        assert page.is_burger_header_visible() is True, 'Переход в подраздел "Конструктор" не произошел'

    @allure.title('Проверка всплывающего окна с деталями ингредиента')
    @allure.description('Проверка открытия всплывающего окна с при клике на ингредиент')
    def test_open_modal_by_clicking_ingredient(self, driver):
        page = HomePage(driver)

        page.click_on_ingredient(INGREDIENT_NAME)

        assert page.is_modal_ingredient_visible(INGREDIENT_NAME) is True, f'Модальное окно ингредиента "{INGREDIENT_NAME}" не отображается'

    @allure.title('Проверка закрытия всплывающего окна с деталями ингредиента')
    @allure.description('Проверка закрытия всплывающего окна с при клике на крестик')
    def test_closing_modal_by_clicking_cross(self, driver):
        page = HomePage(driver)

        page.click_on_ingredient(INGREDIENT_NAME)
        page.click_on_cross_modal()

        assert page.is_modal_ingredient_invisible(INGREDIENT_NAME) is True, f'Модальное окно ингредиента "{INGREDIENT_NAME}" не закрылось'

    @allure.title('Проверка добавления ингредиента в заказ')
    @allure.description('При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_ingredient_added_to_order(self, driver):
        page = HomePage(driver)

        page.drag_and_drop_ingredient(INGREDIENT_NAME)

        assert page.is_counter_ingredient_invisible(INGREDIENT_NAME, 1) is True, f'Каунтер ингредиента "{INGREDIENT_NAME}" не равен 1'

    @allure.title('Залогиненный пользователь может оформить заказ')
    @allure.description('Проверка залогиненный пользователь может оформить заказ')
    def test_logged_in_user_can_create_order(self, driver, register_new_user_and_return_credentials):
        page = HomePage(driver)
        password, email, _ = register_new_user_and_return_credentials
        ing_1, ing_2, _ = BURGER_INGREDIENTS

        page.login(email=email, password=password)
        page.drag_and_drop_ingredient(ing_1)
        page.drag_and_drop_ingredient(ing_2)
        page.click_on_create_order_button()

        assert page.is_modal_order_visible() is True, 'Модальное окно заказа не отображается'
