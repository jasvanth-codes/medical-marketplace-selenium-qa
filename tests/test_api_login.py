import requests

LOGIN_API = "https://medical-equipment-backend-9uie.onrender.com/api/auth/login"

def test_api_login_invalid_credentials():
    payload = {
        "email": "wronguser@example.com",
        "password": "WrongPass@123"
    }
    response = requests.post(LOGIN_API, json=payload, timeout=30)
    assert response.status_code == 401, f"Expected 401, got {response.status_code}"
    data = response.json()
    assert data.get("success") is False
    assert data.get("message") == "Invalid Email or Password"
