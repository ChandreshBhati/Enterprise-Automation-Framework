import requests
import allure
import pytest

BASE_URL = "https://infinity-api.hammoq.com/api/v1"

@allure.suite("Admin APIs")
@allure.title("Test: Approve Credits to User")
def test_approve_credits(admin_token):
    # The admin_token fixture is automatically passed from conftest.py
    url = f"{BASE_URL}/admin/get-all-users"
    
    # Define headers including the Bearer token for authentication
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Define query parameters for pagination
    params = {
        "page": 1,
        "limit": 50
    }
    
    # Execute the GET request   
    response = requests.get(url, headers=headers, params=params)
    
    # --- QA Assertions ---
    
    # Verify the API returns a successful 200 status code
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
    
    # Parse the JSON response body
    data = response.json()
    
    # Verify that the expected data structure keys are present in the response
    assert "infinityUsers" in data, "The 'infinityUsers' key is missing from the response."
    assert "totalCounts" in data, "The 'totalCounts' key is missing from the response."
    assert "totalPages" in data, "The 'totalPages' key is missing from the response."
    
    # Verify the pagination logic: The server should not return more users than the requested limit
    assert len(data["infinityUsers"]) <= 50, f"Pagination limit broken! Received {len(data['infinityUsers'])} users."
    
    print(f"\nSuccess! Total Users Found: {data['totalCounts']}")
    
    
@allure.suite("Admin APIs")
@allure.title("Test: Update User Status (Deactivate and Activate)")
def test_update_user_status(admin_token):
    # Using the dummy user ID you created earlier for safe testing
    test_user_id = "69e6070056658acc57ea0510"
    url = f"{BASE_URL}/admin/user-status/{test_user_id}"
    
    headers = {
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
    
    # Step 1: Deactivate the user
    payload_deactivate = {
        "deactivated": True
    }
    
    response_deactivate = requests.post(url, headers=headers, json=payload_deactivate)
    
    # Assertions for Deactivation
    assert response_deactivate.status_code == 200, f"Expected 200, got {response_deactivate.status_code}"
    
    response_data = response_deactivate.json()
    assert "message" in response_data, "Response missing 'message' key"
    assert response_data["message"] == "User Deactivated successfully", "Deactivation message mismatch"
    
    # Step 2: Reactivate the user (Cleanup step to restore original state)
    payload_activate = {
        "deactivated": False
    }
    
    response_activate = requests.post(url, headers=headers, json=payload_activate)
    
    # Assertions for Reactivation
    assert response_activate.status_code == 200, f"Expected 200, got {response_activate.status_code}"
    
    print("\nSuccess! User deactivated and then safely reactivated.")

@allure.suite("Admin APIs")
@allure.title("Test: Approve Credits to User")
def test_approve_credits(admin_token):
    # Setup the target user ID and endpoint
    test_user_id = "69e6070056658acc57ea0510"
    url = f"{BASE_URL}/admin/approve-credits/{test_user_id}"
    
    # Define headers with the authorization token
    headers = {
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
    
    # Define the payload (Adding 5 credits for testing)
    payload = {
        "approvedCredits": 5
    }
    
    # Send the POST request
    response = requests.post(url, headers=headers, json=payload)
    
    # Assertions to verify the API behavior
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify the success message
    assert "message" in response_data, "The response does not contain a 'message' key"
    assert response_data["message"] == "Credits approved successfully", "Unexpected success message"
    
    print("\nSuccess! Credits were successfully approved for the test user.")
    
@allure.suite("Admin APIs")
@allure.title("Test: Get All Users Detailed Usage Data (With Date Filter)")
def test_get_users_usage_data(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/get-users-data"
    
    # Define headers with the authorization token
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Define Query Parameters (Params in Postman)
    # Using a general date range for testing
    query_params = {
        "startDate": "2024-01-01",
        "endDate": "2024-12-31"
    }
    
    # Send the GET request with params
    response = requests.get(url, headers=headers, params=query_params)
    
    # Assertions to verify the API behavior
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Based on the documentation, the response should be a List (Array)
    assert isinstance(response_data, list), "The response data format is incorrect. Expected a list."
    
    # Check if the list is not completely broken (even an empty list [] is valid and has a length of 0)
    print(f"\nSuccess! Successfully fetched usage data. Number of records found: {len(response_data)}")
    
@allure.suite("Admin APIs")
@allure.title("Test: Get Users for Organisation (Search/Filter)")
def test_get_organisation_users(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/get-organisation-users"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Define Query Parameters (Testing both 'admin' and 'search' filters)
    query_params = {
        "admin": "true",
        "search": "hammoq"
    }
    
    # Send the GET request with a 20-second timeout to prevent infinite hanging (504 Error fix)
    try:
        response = requests.get(url, headers=headers, params=query_params, timeout=20)
        
        # Assertions
        assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
        response_data = response.json()
        
        assert "message" in response_data, "The response does not contain a 'message' key"
        assert response_data["message"] == "users fetched successfully.", "Unexpected success message"
        assert "data" in response_data, "The response does not contain a 'data' key"
        assert isinstance(response_data["data"], list), "The 'data' field should be a list"
        
        print(f"\nSuccess! Successfully fetched {len(response_data['data'])} users with search term 'hammoq'.")
        
    except requests.exceptions.Timeout:
        # Failing the test gracefully if the server is still too slow
        pytest.fail("Server took too long to respond (more than 20 seconds). This is a backend performance issue!")
        
@allure.suite("Admin APIs")
@allure.title("Test: Get User Settings")
def test_get_user_settings(admin_token):
    # Using the same dummy user ID for consistency
    test_user_id = "69e6070056658acc57ea0510"
    url = f"{BASE_URL}/admin/user-settings/{test_user_id}"
    
    # Define headers with the authorization token
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Send the GET request
    response = requests.get(url, headers=headers)
    
    # Assertions to verify the API behavior
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify the core keys that should be present in the settings object
    assert "_id" in response_data, "The response does not contain the settings document '_id'"
    assert "user" in response_data, "The response does not contain the 'user' ID mapping"
    assert response_data["user"] == test_user_id, "The settings returned belong to a different user!"
    
    # Check for default setting fields mentioned in the documentation
    assert "pricePerCredit" in response_data, "Missing 'pricePerCredit' field"
    assert "skipStripePayment" in response_data, "Missing 'skipStripePayment' field"
    
    print("\nSuccess! User settings fetched (or created) successfully.")

@allure.suite("Admin APIs")
@allure.title("Test: Update User Settings")
def test_update_user_settings(admin_token):
    # Setup the endpoint with the dummy user ID
    test_user_id = "69e6070056658acc57ea0510"
    url = f"{BASE_URL}/admin/update-user-settings/{test_user_id}"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}",
        "Content-Type": "application/json"
    }
    
    # Define the payload based on documentation to update settings
    payload = {
        "uprightApiKeys": ["test_auto_key_001"],
        "pricePerCredit": 0.75,
        "skipStripePayment": True
    }
    
    # Send the POST request
    response = requests.post(url, headers=headers, json=payload)
    
    # Assertions to verify the API behavior
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify if the fields were actually updated in the response
    assert "pricePerCredit" in response_data, "Missing 'pricePerCredit' in response"
    assert response_data["pricePerCredit"] == 0.75, "Price per credit was not updated correctly"
    
    assert "skipStripePayment" in response_data, "Missing 'skipStripePayment' in response"
    assert response_data["skipStripePayment"] is True, "Skip Stripe Payment was not updated correctly"
    
    assert "uprightApiKeys" in response_data, "Missing 'uprightApiKeys' in response"
    assert "test_auto_key_001" in response_data["uprightApiKeys"], "API key was not saved in the array"
    
    print("\nSuccess! User settings updated successfully.")

@allure.suite("Admin APIs")
@allure.title("Test: Get Users or Groups by Query")
def test_get_users_by_query(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/query-users"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Define query parameters (Testing search functionality and admin filter)
    query_params = {
        "searchQuery": "admin",  # Searching for any user with 'admin' in their name/username
        "isAdmin": "true"        # Ensuring we only get admin accounts back
    }
    
    # Send GET request
    response = requests.get(url, headers=headers, params=query_params)
    
    # Assertions
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Validate the structure of the response
    assert "message" in response_data, "Response missing 'message' key"
    assert response_data["message"] == "User Fetch successfully", "Unexpected message received"
    
    assert "users" in response_data, "Response missing 'users' key"
    assert isinstance(response_data["users"], list), "The 'users' field should be a list"
    
    print(f"\nSuccess! Found {len(response_data['users'])} users matching the search query.")
    

@allure.suite("Admin APIs")
@allure.title("Test: Get Product Specifications (Nested Data)")
def test_get_product_specs(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/products-specs"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Define Query Parameters (Using a date range filter)
    query_params = {
        "startDate": "2024-01-01",
        "endDate": "2024-12-31"
    }
    
    # Send GET request
    response = requests.get(url, headers=headers, params=query_params, timeout=25)
    
    # Assertions
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify mandatory keys
    assert "message" in response_data, "Response missing 'message' key"
    assert response_data["message"] == "Fetched successfully", "Unexpected success message"
    
    assert "productsSpecs" in response_data, "Response missing 'productsSpecs' key"
    assert isinstance(response_data["productsSpecs"], list), "The 'productsSpecs' field should be a list"
    
    print(f"\nSuccess! Successfully fetched product specifications list.")

@allure.suite("Admin APIs")
@allure.title("Test: Upright Top Products (Check Data Limit)")
def test_upright_top_products(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/upright-top-products"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Send GET request without adminId to verify the default limit of 20
    response = requests.get(url, headers=headers, timeout=25)
    
    # Assertions
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify mandatory keys
    assert "message" in response_data, "Response missing 'message' key"
    assert response_data["message"] == "success", "Unexpected success message"
    
    assert "data" in response_data, "Response missing 'data' key"
    assert isinstance(response_data["data"], list), "The 'data' field should be a list"
    
    # Verify the limit logic mentioned in the documentation
    # (If no adminId is passed, the limit should be 20)
    assert len(response_data["data"]) <= 20, "The API returned more than 20 items, breaking the limit rule!"
    
    print(f"\nSuccess! Successfully fetched {len(response_data['data'])} top products.")
    
    
@allure.suite("Admin APIs")
@allure.title("Test: Get Unique Product Categories (Check Sorting and Nulls)")
def test_get_unique_product_categories(admin_token):
    # Setup the endpoint
    url = f"{BASE_URL}/admin/top-products-categories"
    
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # API call
    response = requests.get(url, headers=headers, timeout=60)
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    # var responseData = pm.response.json();
    response_data = response.json()
    
    assert "data" in response_data, "Response missing 'data' key"
    
    # var categories = responseData.data;  
    categories = response_data["data"]
    
    # Check 1: Ensure no null values exist
    # pm.expect(categories).to.not.include(null);
    # pm.expect(categories).to.not.include("");
    assert None not in categories, "Category list should not contain null values"
    assert "" not in categories, "Category list should not contain empty string values"
    
    # Check 2: Ensure list is sorted A-Z
    # var originalCategories = responseData.data;
    original_categories = list(categories)
    
    # var sortedCategories = [...originalCategories].sort();
    sorted_categories = sorted(original_categories)
    
    # pm.expect(originalCategories).to.eql(sortedCategories);
    assert original_categories == sorted_categories, f"Category list is not sorted A-Z! Original: {original_categories}, Sorted: {sorted_categories}"
    
    print("\nSuccess! Both Postman validations (Null Check & A-Z Sorting) passed in Pytest.")

@allure.suite("Admin APIs")
@allure.title("Test: Get Organisation Details (Usage and Settings)")
def test_get_organisation_details(admin_token):
    # Setup the endpoint with a dummy organization/admin ID
    test_org_id = "69e6070056658acc57ea0510"
    url = f"{BASE_URL}/admin/get-organisation-user-details/{test_org_id}"
    
    # Define headers
    headers = {
        "Authorization": f"Bearer {admin_token}"
    }
    
    # Send GET request with timeout
    response = requests.get(url, headers=headers, timeout=25)
    
    # Assertions
    assert response.status_code == 200, f"Expected 200 OK, but got {response.status_code}"
    
    response_data = response.json()
    
    # Verify the core structure of the response
    assert "message" in response_data, "Response missing 'message' key"
    assert response_data["message"] == "Organisation details fetched successfully", "Unexpected message"
    
    # Verify that the 'details' object exists and contains expected aggregation keys
    assert "details" in response_data, "Response missing 'details' object"
    details = response_data["details"]
    assert "totalAvailableCredits" in details, "Missing 'totalAvailableCredits' in details"
    assert "usersCount" in details, "Missing 'usersCount' in details"
    assert "usersDetails" in details, "Missing 'usersDetails' mapping in details"
    
    # Verify that the 'setting' object is returned (auto-created if it didn't exist)
    assert "setting" in response_data, "Response missing 'setting' object"
    settings = response_data["setting"]
    assert "pricePerCredit" in settings, "Missing 'pricePerCredit' in settings"
    
    print("\nSuccess! Organisation details fetched successfully. All structure checks passed.")