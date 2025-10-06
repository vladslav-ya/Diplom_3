import requests
import random
import string
import pytest
import data

from selenium import webdriver
from data import URL, RESOLUTION


def browser_settings():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(f"--window-size={RESOLUTION[0]},{RESOLUTION[1]}")
    return chrome_options


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param
    if browser_name == 'chrome':
        browser = webdriver.Chrome(options=browser_settings())
    elif browser_name == 'firefox':
        browser = webdriver.Firefox()
    browser.get(URL)
    yield browser
    browser.quit()


@pytest.fixture(scope="class")
def register_new_user_and_return_credentials():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for _ in range(length))
        return random_string

    login_pass = []

    name = generate_random_string(10)
    password = generate_random_string(10)
    email = f"{generate_random_string(10)}@yandex.ru"

    payload = {
        "name": name,
        "password": password,
        "email": email
    }

    response = requests.post(f'{data.URL}/api/auth/register', data=payload)

    if response.status_code == 200:
        login_pass.append(password)
        login_pass.append(email)
        login_pass.append(response.json()["accessToken"])

    yield login_pass
    if len(login_pass) != 0:
        delete_response = requests.delete(f'{data.URL}/api/auth/user', headers={"Authorization": login_pass[2]})
        assert delete_response.status_code == 202
