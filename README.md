# Medical Equipment Marketplace - QA Automation Suite

Automated UI and API test suite for **MedEquip - Medical Equipment Marketplace** built with Python, Selenium 4, Pytest, and Requests using the Page Object Model (POM).

## Targets Under Test
- **Frontend:** [https://medical-equipment-marketplace.netlify.app](https://medical-equipment-marketplace.netlify.app)
- **Backend API:** [https://medical-equipment-backend-9uie.onrender.com/api/auth/login](https://medical-equipment-backend-9uie.onrender.com/api/auth/login)

## Test Coverage (16/16 Passing)
- **Login Validation (test_login_pytest.py & tests/test_login_pom.py):** Empty fields, missing password/email HTML5 validation, and invalid credentials error handling (POM refactored in pages/login_page.py).
- **Search & Filter (test_search_filter_pytest.py):** Product navigation, category dropdown filtering, price sorting, and equipment search query.
- **Cart & Wishlist (tests/test_cart_wishlist.py):** Empty-state rendering and Continue Shopping navigation.
- **API Testing (tests/test_api_login.py):** Direct POST /api/auth/login verification for 401 Unauthorized and JSON response payload.

## Project Structure
- pages/login_page.py
- tests/test_api_login.py
- tests/test_cart_wishlist.py
- tests/test_login_pom.py
- screenshots/
- test_login_pytest.py
- test_search_filter_pytest.py
- master_qa_report.html
- requirements.txt
- .gitignore

## How to Run
1. Install dependencies: pip install -r requirements.txt
2. Run full suite: python -m pytest -v --html=master_qa_report.html --self-contained-html
