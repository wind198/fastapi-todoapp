#!/usr/bin/env python3
"""
Test script for the authentication system
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_auth_system():
    print("Testing FastAPI Authentication System")
    print("=" * 50)
    
    # Test 1: Register a new user
    print("\n1. Registering a new user...")
    register_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 201:
        print("✅ User registered successfully!")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ Registration failed: {response.text}")
        return
    
    # Test 2: Login with the user
    print("\n2. Logging in...")
    login_data = {
        "username": "testuser",
        "password": "testpassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("✅ Login successful!")
        token_data = response.json()
        print(f"Response: {json.dumps(token_data, indent=2)}")
        access_token = token_data["access_token"]
    else:
        print(f"❌ Login failed: {response.text}")
        return
    
    # Test 3: Access protected route
    print("\n3. Accessing protected route...")
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(f"{BASE_URL}/auth/protected", headers=headers)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("✅ Protected route accessed successfully!")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ Protected route access failed: {response.text}")
    
    # Test 4: Get current user info
    print("\n4. Getting current user info...")
    response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("✅ User info retrieved successfully!")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ User info retrieval failed: {response.text}")
    
    # Test 5: Logout
    print("\n5. Logging out...")
    response = requests.post(f"{BASE_URL}/auth/logout", headers=headers)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("✅ Logout successful!")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    else:
        print(f"❌ Logout failed: {response.text}")
    
    # Test 6: Try to access protected route after logout (should fail)
    print("\n6. Trying to access protected route after logout...")
    response = requests.get(f"{BASE_URL}/auth/protected", headers=headers)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 401:
        print("✅ Correctly denied access after logout!")
    else:
        print(f"❌ Unexpected response: {response.text}")
    
    print("\n" + "=" * 50)
    print("Authentication system test completed!")

if __name__ == "__main__":
    test_auth_system()
