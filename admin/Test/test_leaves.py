import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Leaves import Leaves
from Utilities.utilities import USERNAME, PASSWORD, LEAVE_EMPLOYEE_NAME


def test_leaves_page(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves_menu()
    time.sleep(3)

    assert leaves.is_all_leaves_displayed()
    assert leaves.is_pending_displayed()
    assert leaves.is_approved_displayed()
    assert leaves.is_rejected_displayed()
    assert "leave requests" in leaves.get_heading_text().lower()


def test_leaves_filter_and_search(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves_menu()
    time.sleep(3)

    leaves.click_filter_icon()
    time.sleep(2)
    assert leaves.is_full_day_option_displayed()

    leaves.click_full_day_option()
    time.sleep(2)
    assert leaves.is_clear_all_displayed()

    leaves.click_clear_all()
    time.sleep(2)

    leaves.enter_search(LEAVE_EMPLOYEE_NAME)
    time.sleep(3)
    assert LEAVE_EMPLOYEE_NAME.lower() in leaves.get_first_employee_name().lower()


def test_leave_view_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves_menu()
    time.sleep(3)

    leaves.click_first_view_icon()
    time.sleep(2)
    assert leaves.is_balance_popup_displayed()

    leaves.click_popup_close()
    time.sleep(2)
    assert leaves.is_balance_popup_closed()
