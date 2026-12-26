import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://medical-equipment-marketplace.netlify.app"

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

def test_cart_empty_state(driver):
    driver.get(f"{BASE_URL}/cart")
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'Your cart is empty')]"))
    )
    assert "Your Shopping Cart" in driver.find_element(By.TAG_NAME, "body").text
    driver.save_screenshot("screenshots/cart_tc01_empty.png")

def test_cart_continue_shopping_button(driver):
    driver.get(f"{BASE_URL}/cart")
    btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Continue Shopping')]"))
    )
    btn.click()
    WebDriverWait(driver, 10).until(
        lambda d: "/cart" not in d.current_url
    )
    assert "/cart" not in driver.current_url
    driver.save_screenshot("screenshots/cart_tc02_continue_shopping.png")

def test_wishlist_empty_state(driver):
    driver.get(f"{BASE_URL}/wishlist")
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), 'No Wishlist Items')]"))
    )
    assert "My Wishlist" in driver.find_element(By.TAG_NAME, "body").text
    driver.save_screenshot("screenshots/wishlist_tc01_empty.png")
