import pytest
import requests

# API base URL
BASE_URL = "https://infinity-api.hammoq.com/api/v1"

# scope="session" means this fixture will run once per test session, and the returned value (admin token) will be shared across all tests that use this fixture.
@pytest.fixture(scope="session")
def admin_token():
    print("\n[API Setup] Generating Admin Token...")
    login_url = f"{BASE_URL}/admin/create-session"
    
    # Postman body tab
    payload = {
        "username": "admin",
        "password": "29f3%(vWaJHXJqT],sUFddt5"
    }
    
    # Request send
    response = requests.post(login_url, json=payload)
    
    # If login fails, raise an error with the status code for easier debugging. This will immediately stop the tests that depend on this fixture, which is desirable since they can't run without a valid token.
    assert response.status_code == 200, f"Login Failed! Status Code: {response.status_code}"
    
    # Extract the token from the response JSON. The exact key ('token') may need to be adjusted based on the actual API response structure.
    token = response.json().get("token")
    return token