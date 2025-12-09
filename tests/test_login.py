import pytest
from pages.login_page import LoginPage
from utils.driver_setup import create_driver

@pytest.mark.smoke
def test_valid_login():
    driver = create_driver()
    page = LoginPage(driver)

    page.open()
    page.login("student", "Password123")

    # basic assertion: url contains success path
    assert "logged-in-successfully" in driver.current_url

    # another basic check: h1 text
    h1 = driver.find_element("tag name", "h1").text
    assert "Logged In Successfully" in h1

    driver.quit()
