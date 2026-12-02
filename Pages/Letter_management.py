from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException


class LetterManagement:

    def __init__(self, driver):
        self.driver = driver

        self.new_letter_button = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[1]/div[2]/button/span')
        self.service_letter_option = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[1]/div[2]/div/button[1]')
        self.offer_letter_option = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[1]/div[2]/div/button[2]')
        self.document_type_dropdown = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[2]/div[1]')
        self.search_box = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/div/input')
        self.service_letter_heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div/h2')
        self.offer_letter_heading = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/div/div/h2')
        self.back_arrow = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div/div/button')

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

    def click_new_letter(self):
        self._click(self.new_letter_button)

    def is_service_letter_option_displayed(self):
        return self._is_displayed(self.service_letter_option)

    def click_service_letter(self):
        self._click(self.service_letter_option)

    def is_offer_letter_option_displayed(self):
        return self._is_displayed(self.offer_letter_option)

    def click_offer_letter(self):
        self._click(self.offer_letter_option)

    def is_document_type_displayed(self):
        return self._is_displayed(self.document_type_dropdown)

    def is_search_displayed(self):
        return self._is_displayed(self.search_box)

    def get_service_letter_heading_text(self):
        return self._get_text(self.service_letter_heading)

    def get_offer_letter_heading_text(self):
        return self._get_text(self.offer_letter_heading)

    def click_back_arrow(self):
        self._click(self.back_arrow)
