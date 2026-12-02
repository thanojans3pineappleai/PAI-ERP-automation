import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard


def test_notifications(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    before = driver.page_source

    dash_board.click_notification_bell()
    time.sleep(3)

    assert driver.page_source != before
