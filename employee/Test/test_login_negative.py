import time
from Pages.Login_page import LoginPage


def test_invalid_username_and_password(driver):
    login_page = LoginPage(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI098")
    time.sleep(1)

    login_page.enter_password("Humaiz#1235")
    time.sleep(1)

    login_page.click_login()
    time.sleep(3)

    assert "/login" in driver.current_url


def test_valid_username_invalid_password(driver):
    login_page = LoginPage(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    time.sleep(1)

    login_page.enter_password("Humaiz#1235")
    time.sleep(1)

    login_page.click_login()
    time.sleep(3)

    assert "/login" in driver.current_url
