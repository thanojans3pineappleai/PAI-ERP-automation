import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Utilities.utilities import USERNAME, PASSWORD


def test_logout(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_logout()
    time.sleep(3)

    assert "/login" in driver.current_url
