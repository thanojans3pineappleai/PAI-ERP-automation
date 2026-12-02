from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Attendance:

    def __init__(self, driver):
        self.driver = driver

        self.heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/h1')
        self.present_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[1]/article[2]')
        self.late_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[1]/article[3]')
        self.absent_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[1]/article[4]')
        self.search_box = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[2]/div[2]/label/input')
        self.clear_filters_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[2]/div[1]/div/button')
        self.first_employee_name = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/section[3]/div[1]/table/tbody/tr[1]/td[1]/div/span')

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

    def _type(self, locator, value):
        field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
        field.clear()
        field.send_keys(value)

    def get_heading_text(self):
        return self._get_text(self.heading)

    def is_present_displayed(self):
        return self._is_displayed(self.present_card)

    def is_late_displayed(self):
        return self._is_displayed(self.late_card)

    def is_absent_displayed(self):
        return self._is_displayed(self.absent_card)

    def enter_search(self, value):
        self._type(self.search_box, value)

    def click_clear_filters(self):
        self._click(self.clear_filters_button)

    def get_first_employee_name(self):
        return self._get_text(self.first_employee_name)
