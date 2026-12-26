import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    driver.get("https://medical-equipment-marketplace.netlify.app/login")
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
    )

    driver.find_element(By.CSS_SELECTOR, "input[type='email']").send_keys("wronguser@example.com")
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys("WrongPass@123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(5)

    print("\n--- API / FETCH / XHR REQUESTS CAPTURED ---")
    logs = driver.get_log("performance")
    for entry in logs:
        msg = json.loads(entry["message"])["message"]
        if msg["method"] == "Network.responseReceived":
            resp = msg["params"]["response"]
            url = resp["url"]
            if "netlify.app" not in url and any(k in url for k in ["api", "login", "auth", "onrender", "railway", "vercel"]):
                print(f"URL: {url}")
                print(f"Status: {resp['status']} {resp['statusText']}")
                print(f"Content-Type: {resp.get('mimeType', '')}")
                print("-" * 50)
finally:
    driver.quit()
