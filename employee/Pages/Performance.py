from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class Performance:

    def __init__(self, driver):
        self.driver = driver

        self.view_remarks_link = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[2]/div[1]/table/tbody/tr/td[8]/span')
        self.remarks_popup_title = (By.XPATH, '//*[@id="root"]/div/div[2]/div/div/div[4]/div/div[1]/h2')

    def click_view_remarks(self):
        link = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.view_remarks_link)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", link
        )
        self.driver.execute_script("arguments[0].click();", link)

    def is_remarks_popup_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.remarks_popup_title)
            )
            return True
        except TimeoutException:
            return False
