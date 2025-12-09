from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    _url = "https://practicetestautomation.com/practice-test-login/"
    _username = (By.ID, "username")
    _password = (By.NAME, "password")
    _button = (By.XPATH, "//button[@class='btn']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self._url)

    def login(self, username: str, password: str):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self._username))
        self.driver.find_element(*self._username).send_keys(username)

        wait.until(EC.visibility_of_element_located(self._password))
        self.driver.find_element(*self._password).send_keys(password)

        wait.until(EC.element_to_be_clickable(self._button))
        self.driver.find_element(*self._button).click()
