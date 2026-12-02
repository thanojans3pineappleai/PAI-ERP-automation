import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class Dashboard:

    def __init__(self, driver):
        self.driver = driver

        self.notifications = (By.XPATH, '//*[@id="root"]/div/div[2]/header/div[2]')
        self.profile = (By.XPATH, '//*[@id="root"]/div/div[2]/header/div[3]')

        self.dashboard_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[1]')
        self.my_tasks_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[2]')
        self.leaves_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[3]')
        self.performance_menu = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[4]')
        self.logout_button = (By.XPATH, '//*[@id="root"]/div/div[1]/nav/a[5]')

        self.sign_in_time = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div[1]/div[2]')
        self.break_time = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[1]/div[2]/div[2]/p[1]')
        self.sign_out_time = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[2]/div[1]/div[2]')
        self.total_days = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[1]/div[2]/div[2]/div[2]/p[1]')
        self.take_break_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[1]')
        self.sign_in_out_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div[2]/button[2]')

        self.employee_id_badge = (By.XPATH, "//*[contains(text(),'PAI099')]")
        self.uploaded_documents = (By.XPATH, "//*[contains(text(),'Uploaded Documents')]")
        self.reporting_structure = (By.XPATH, "//*[contains(text(),'Reporting Structure')]")
        self.rules_and_regulations = (By.XPATH, "//*[contains(text(),'Rules and Regulations')]")

    def _click(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def _scroll_and_click(self, locator):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        time.sleep(1)
        self.driver.execute_script("arguments[0].click();", element)

    def _get_text(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        ).text

    def _is_displayed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def click_notification_bell(self):
        self._click(self.notifications)

    def click_profile(self):
        self._click(self.profile)

    def click_dashboard_menu(self):
        self._click(self.dashboard_menu)

    def click_my_tasks(self):
        self._click(self.my_tasks_menu)

    def click_leaves(self):
        self._click(self.leaves_menu)

    def click_performance(self):
        self._click(self.performance_menu)

    def click_logout(self):
        self._click(self.logout_button)

    def get_sign_in_time(self):
        return self._get_text(self.sign_in_time)

    def get_sign_out_time(self):
        return self._get_text(self.sign_out_time)

    def get_break_time(self):
        return self._get_text(self.break_time)

    def get_total_days(self):
        return self._get_text(self.total_days)

    def click_take_break(self):
        self._click(self.take_break_button)

    def click_sign_in_out(self):
        self._click(self.sign_in_out_button)

    def is_employee_id_displayed(self):
        return self._is_displayed(self.employee_id_badge)

    def is_upload_document_displayed(self):
        return self._is_displayed(self.uploaded_documents)

    def click_reporting_structure(self):
        self._scroll_and_click(self.reporting_structure)

    def click_rules_and_regulations(self):
        self._scroll_and_click(self.rules_and_regulations)
