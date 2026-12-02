import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Leaves import Leaves


def test_apply_leave_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves()
    time.sleep(3)

    leaves.click_apply_leave()
    time.sleep(3)

    assert leaves.is_leave_popup_displayed()


def test_leave_type_options(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves()
    time.sleep(3)

    leaves.click_apply_leave()
    time.sleep(3)

    leaves.click_leave_type_dropdown()
    time.sleep(2)

    assert leaves.is_full_day_displayed()
    assert leaves.is_half_day_displayed()
    assert leaves.is_hours_permission_displayed()


def test_submit_empty_leave_form(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves()
    time.sleep(3)

    leaves.click_apply_leave()
    time.sleep(3)

    leaves.click_submit()
    time.sleep(2)

    assert leaves.is_leave_popup_displayed()
