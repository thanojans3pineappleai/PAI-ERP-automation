import time
from Pages.Login_page import LoginPage
from Pages.Dashboard import Dashboard


def test_sidebar_menu(driver):
    login_page = LoginPage(driver)
    dash_board = Dashboard(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    time.sleep(2)

    login_page.enter_username("PAI099")
    login_page.enter_password("Humaiz#1234")
    login_page.click_login()
    time.sleep(5)

    dashboard_url = driver.current_url

    dash_board.click_my_tasks()
    time.sleep(3)
    my_tasks_url = driver.current_url
    assert my_tasks_url != dashboard_url

    dash_board.click_leaves()
    time.sleep(3)
    leaves_url = driver.current_url
    assert leaves_url != my_tasks_url

    dash_board.click_performance()
    time.sleep(3)
    performance_url = driver.current_url
    assert performance_url != leaves_url

    dash_board.click_dashboard_menu()
    time.sleep(3)
    assert driver.current_url == dashboard_url
