import pytest
from selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def login_page():
    driver = webdriver.Chrome()
    driver.maximize_window()
    page = LoginPage(driver)
    page.load()
    yield page
    driver.quit()

def test_pom_empty_both(login_page):
    login_page.click_login()
    assert "/login" in login_page.driver.current_url
    assert login_page.get_email_validation() != ""

def test_pom_empty_password(login_page):
    login_page.enter_email("qa_test@example.com")
    login_page.click_login()
    assert "/login" in login_page.driver.current_url
    assert login_page.get_password_validation() != ""

def test_pom_empty_email(login_page):
    login_page.enter_password("SomePass@123")
    login_page.click_login()
    assert "/login" in login_page.driver.current_url
    assert login_page.get_email_validation() != ""

def test_pom_invalid_credentials(login_page):
    login_page.enter_email("wronguser@example.com")
    login_page.enter_password("WrongPass@123")
    login_page.click_login()
    err_text = login_page.wait_for_invalid_error()
    assert "Invalid Email or Password" in err_text
