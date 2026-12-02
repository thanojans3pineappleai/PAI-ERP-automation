from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class Projects:

    def __init__(self, driver):
        self.driver = driver

        self.total_project_card = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[2]/div/div[1]/div[1]')
        self.new_project_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[1]/div/button/img')
        self.popup_heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[4]/div/div[1]/div')
        self.popup_name_input = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[4]/div/div[2]/form/input')
        self.popup_description = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[4]/div/div[2]/form/textarea')
        self.popup_close = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[4]/div/div[1]/button/img')
        self.filter_icon = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[3]/div[1]/div[2]/div[1]/button/img')
        self.active_option = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[3]/div[1]/div[2]/div[1]/div/div/button[1]/span[1]')
        self.search_box = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[3]/div[1]/div[2]/div[2]/input')
        self.first_project_name = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div[3]/div[2]/div[1]/div[1]/div/div[2]/div[1]')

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

    def _is_closed(self, locator):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(locator)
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

    def is_total_project_displayed(self):
        return self._is_displayed(self.total_project_card)

    def click_new_project(self):
        self._click(self.new_project_button)

    def is_popup_heading_displayed(self):
        return self._is_displayed(self.popup_heading)

    def is_popup_heading_closed(self):
        return self._is_closed(self.popup_heading)

    def is_popup_name_displayed(self):
        return self._is_displayed(self.popup_name_input)

    def is_popup_description_displayed(self):
        return self._is_displayed(self.popup_description)

    def click_popup_close(self):
        self._click(self.popup_close)

    def click_filter_icon(self):
        self._click(self.filter_icon)

    def is_active_option_displayed(self):
        return self._is_displayed(self.active_option)

    def enter_search(self, value):
        self._type(self.search_box, value)

    def get_first_project_name(self):
        return self._get_text(self.first_project_name)
