import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

HOME_URL = "https://medical-equipment-marketplace.netlify.app/"

SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='Search medical equipment...']")
PRODUCTS_LINK = (By.CSS_SELECTOR, "a[href='/products']")
ALL_SELECTS = (By.TAG_NAME, "select")

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(HOME_URL)
    WebDriverWait(browser, 15).until(EC.visibility_of_element_located(SEARCH_INPUT))
    yield browser
    browser.quit()

def test_tc01_navigate_to_products(driver):
    driver.find_element(*PRODUCTS_LINK).click()
    WebDriverWait(driver, 10).until(EC.url_contains("/products"))
    assert "/products" in driver.current_url
    driver.save_screenshot("screenshots/search_tc01_products.png")

def test_tc02_filter_by_category(driver):
    selects = driver.find_elements(*ALL_SELECTS)
    assert len(selects) >= 1, "Category dropdown not found"
    category = Select(selects[0])
    category.select_by_visible_text("Diagnostics")
    time.sleep(1)
    assert category.first_selected_option.text == "Diagnostics"
    driver.save_screenshot("screenshots/search_tc02_category.png")

def test_tc03_sort_price_low_to_high(driver):
    selects = driver.find_elements(*ALL_SELECTS)
    assert len(selects) >= 2, "Sort dropdown not found"
    sort_dd = Select(selects[1])
    sort_dd.select_by_visible_text("Price: Low to High")
    time.sleep(1)
    assert sort_dd.first_selected_option.text == "Price: Low to High"
    driver.save_screenshot("screenshots/search_tc03_sort.png")

def test_tc04_search_equipment(driver):
    search_box = driver.find_element(*SEARCH_INPUT)
    search_box.clear()
    search_box.send_keys("monitor")
    time.sleep(2)
    assert search_box.get_attribute("value") == "monitor"
    driver.save_screenshot("screenshots/search_tc04_query.png")
