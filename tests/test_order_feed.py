import allure

from pages.order_feed_page import OrderFeed
from data import BURGER_INGREDIENTS


class TestOrderFeed:

    @allure.title('Открытие модального окна зазаказ при клике на него')
    @allure.description('Проверка если кликнуть на заказ, откроется всплывающее окно с деталями')
    def test_open_modal_by_clicking(self, driver, register_new_user_and_return_credentials):
        page = OrderFeed(driver)
        password, email, _ = register_new_user_and_return_credentials
        ing_1, ing_2, name = BURGER_INGREDIENTS

        page.login(email=email, password=password)
        page.drag_and_drop_ingredient(ing_1)
        page.drag_and_drop_ingredient(ing_2)
        page.click_on_create_order_button()
        page.wait_order_load()
        page.click_on_cross_modal()

        page.click_personal_account()
        page.click_order_history_link()
        page.click_order_in_history(name)

        assert page.is_modal_order_in_history_visible(name) is True, f'Заказ {name}, не отображается в истории'

    @allure.title('Отображение заказа в Ленте Заказов')
    @allure.description('Проверка отображения заказа в Ленте Заказов')
    def test_order_in_order_feed_visible(self, driver, register_new_user_and_return_credentials):
        page = OrderFeed(driver)
        password, email, _ = register_new_user_and_return_credentials
        ing_1, ing_2, name = BURGER_INGREDIENTS

        page.login(email=email, password=password)
        page.drag_and_drop_ingredient(ing_1)
        page.drag_and_drop_ingredient(ing_2)
        page.click_on_create_order_button()
        page.wait_order_load()
        page.click_on_cross_modal()

        page.click_order_feed_section()

        assert page.is_order_visible(name) is True, f'Заказ {name}, не отображается в Ленте Заказов'

    @allure.title('При создании нового заказа счётчик Выполнено за всё время увеличивается')
    @allure.description('Проверка при создании нового заказа счётчик Выполнено за всё время увеличивается')
    def test_count_increase_by_order(self, driver, register_new_user_and_return_credentials):
        page = OrderFeed(driver)
        password, email, _ = register_new_user_and_return_credentials
        ing_1, ing_2, name = BURGER_INGREDIENTS

        page.login(email=email, password=password)
        page.click_order_feed_section()
        pre_total = page.get_total_count()
        pre_total_today = page.get_total_count_today()

        page.click_constructor_section()
        page.drag_and_drop_ingredient(ing_1)
        page.drag_and_drop_ingredient(ing_2)
        page.click_on_create_order_button()
        page.wait_order_load()
        page.click_on_cross_modal()

        page.click_order_feed_section()
        total = page.get_total_count()
        total_today = page.get_total_count_today()

        assert pre_total < total and pre_total_today < total_today, 'Кол-во заказов не увеличилось'

    @allure.title('После оформления заказа его номер появляется в разделе В работе')
    @allure.description('Проверка после оформления заказа его номер появляется в разделе В работе')
    def test_work_in_progress_by_order(self, driver, register_new_user_and_return_credentials):
        page = OrderFeed(driver)
        password, email, _ = register_new_user_and_return_credentials
        ing_1, ing_2, _ = BURGER_INGREDIENTS

        page.login(email=email, password=password)
        page.click_constructor_section()
        page.drag_and_drop_ingredient(ing_1)
        page.drag_and_drop_ingredient(ing_2)
        page.click_on_create_order_button()
        page.wait_order_load()

        number = page.get_number_modal_order()
        page.click_on_cross_modal()

        page.click_order_feed_section()
        progress_number = page.get_in_progress_number_order()

        assert number in progress_number, 'Заказ отсутсвует в секции "В работе"'
