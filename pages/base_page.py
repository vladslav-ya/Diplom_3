import time
from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @property
    def wait(self):
        return WebDriverWait(self.driver, 10)

    def wait_until_visible(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))

    def wait_until_invisible(self, locator):
        self.wait.until(expected_conditions.invisibility_of_element_located(locator))
        time.sleep(3)

    def wait_until_clickable(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))

    def scroll_into_view(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.driver.find_element(*locator))

    def click(self, locator: list):
        self.wait_until_visible(locator)
        self.wait_until_clickable(locator)
        self.scroll_into_view(locator)
        element = self.driver.find_element(*locator)
        element.click()

    def send_keys(self, locator: list, text):
        self.wait_until_visible(locator)
        self.scroll_into_view(locator)
        element = self.driver.find_element(*locator)
        element.send_keys(text)

    def is_element_visible(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_invisible(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def drag_and_drop(self, source_locator, target_locator):
        source = self.driver.find_element(*source_locator)
        target = self.driver.find_element(*target_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def get_text(self, locator: list) -> str:
        self.wait_until_visible(locator)
        self.scroll_into_view(locator)
        element = self.driver.find_element(*locator)
        return element.text
