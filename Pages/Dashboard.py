from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Dashboard:

    def __init__(self, driver):
        self.driver = driver

        self.notification_bell = (By.XPATH, '//*[@id="root"]/div/div[2]/header/div[2]/img')
        self.notifications_heading = (By.XPATH, '//*[@id="root"]/div/div[2]/header/div[2]/div/div/div[1]/h4')
        self.dashboard_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[1]/span')
        self.employees_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[2]/span')
        self.leaves_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[3]')
        self.projects_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[4]')
        self.letter_management_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[5]/span')
        self.settings_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[6]')
        self.logout_button = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[7]')
        self.total_employee_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div/div/article[1]/div[2]')
        self.total_applicant_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div/div/article[2]/div[2]')
        self.today_attendance_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div/div/article[3]/div[2]')
        self.total_projects_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div/div/article[4]')
        self.compose_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[2]/div/section[3]/button')
        self.compose_heading = (By.XPATH, '//*[@id="cm-title"]')
        self.compose_cancel_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[2]/div/div/div/div[5]/button[1]')
        self.attendance_view_all = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[2]/section/div[4]/button')

    def _click(self, locator):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            element.click()
        except WebDriverException:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].click();", element)

    def _scroll_and_click(self, locator):
        self._click(locator)

    def _is_displayed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def _is_closed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def click_notification_bell(self):
        self._click(self.notification_bell)

    def is_notifications_heading_displayed(self):
        return self._is_displayed(self.notifications_heading)

    def click_dashboard_menu(self):
        self._click(self.dashboard_menu)

    def click_employees_menu(self):
        self._click(self.employees_menu)

    def click_leaves_menu(self):
        self._click(self.leaves_menu)

    def click_projects_menu(self):
        self._click(self.projects_menu)

    def click_letter_management_menu(self):
        self._click(self.letter_management_menu)

    def click_settings_menu(self):
        self._click(self.settings_menu)

    def click_logout(self):
        self._click(self.logout_button)

    def is_total_employee_displayed(self):
        return self._is_displayed(self.total_employee_card)

    def is_total_applicant_displayed(self):
        return self._is_displayed(self.total_applicant_card)

    def is_today_attendance_displayed(self):
        return self._is_displayed(self.today_attendance_card)

    def is_total_projects_displayed(self):
        return self._is_displayed(self.total_projects_card)

    def click_compose_message(self):
        self._scroll_and_click(self.compose_button)

    def is_compose_heading_displayed(self):
        return self._is_displayed(self.compose_heading)

    def is_compose_heading_closed(self):
        return self._is_closed(self.compose_heading)

    def click_compose_cancel(self):
        self._click(self.compose_cancel_button)

    def click_attendance_view_all(self):
        self._scroll_and_click(self.attendance_view_all)
