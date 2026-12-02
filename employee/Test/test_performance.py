import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard
from Pages.Performance import Performance


def test_view_remarks_popup(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)
    performance = Performance(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dash_board.click_performance()
    time.sleep(3)

    performance.click_view_remarks()
    time.sleep(3)

    assert performance.is_remarks_popup_displayed()
