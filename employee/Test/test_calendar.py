import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Leaves import Leaves


def test_calendar_next_month(driver):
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

    before = leaves.get_calendar_value()

    leaves.go_to_next_calendar_month()
    time.sleep(2)

    after = leaves.get_calendar_value()

    assert before != after
