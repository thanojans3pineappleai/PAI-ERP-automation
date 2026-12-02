import time
from Pages.Login_page import LoginPage
from Utilities.utilities import USERNAME, PASSWORD


def test_login(driver):
    login_page = LoginPage(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    time.sleep(1)

    login_page.enter_password(PASSWORD)
    time.sleep(1)

    login_page.click_login()
    time.sleep(5)

    assert "/dashboard" in driver.current_url

    login_page.click_logout()
    time.sleep(3)
