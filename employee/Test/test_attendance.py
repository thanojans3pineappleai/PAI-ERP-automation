import time
import pytest
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Utilities.utilities import ATTENDANCE_USERS


def test_attendance(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    for username, password in ATTENDANCE_USERS:
        driver.get("https://pai-erp-qa.pineappleai.cloud/login")
        time.sleep(2)

        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()
        time.sleep(5)

        if "00:00" in dash_board.get_sign_in_time():
            dash_board.click_sign_in_out()
            time.sleep(3)
            assert "00:00" not in dash_board.get_sign_in_time()
            return

        dash_board.click_logout()
        time.sleep(3)

    pytest.skip("All attendance IDs are already signed in today")
