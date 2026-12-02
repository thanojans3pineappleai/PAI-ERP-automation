import time
import pytest
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Leaves import Leaves

NEVIN_USERNAME = "PAI991"
NEVIN_PASSWORD = "HumaizN#1234"


def open_leave_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    leaves = Leaves(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username(NEVIN_USERNAME)
    login_page.enter_password(NEVIN_PASSWORD)
    login_page.click_login()
    time.sleep(5)

    dash_board.click_leaves()
    time.sleep(3)

    leaves.click_apply_leave()
    time.sleep(3)

    leaves.click_leave_type_dropdown()
    time.sleep(1)


@pytest.mark.xfail(reason="BUG_LEAVE_012: past date is not blocked", raises=AssertionError, strict=False)
def test_submit_past_date_leave(driver):
    leaves = Leaves(driver)

    open_leave_popup(driver)

    leaves.open_full_form()

    leave_date = leaves.get_past_weekday()
    leaves.enter_start_date(leave_date)
    leaves.enter_end_date(leave_date)
    leaves.select_reason()

    leaves.click_form_submit()
    time.sleep(2)

    assert leaves.is_leave_popup_displayed()
    assert not leaves.is_leave_submitted()
