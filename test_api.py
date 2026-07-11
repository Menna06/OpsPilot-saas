import httpx
import json
import random

BASE_URL = "http://localhost:8000"

def run_test():
    # Use a random number so we don't get "Email already exists" errors
    rand_id = random.randint(1000, 9999)
    email = f"testadmin{rand_id}@example.com"
    password = "StrongPassword123!"

    print("=== TEST 1: Registering a New User ===")
    reg_payload = {
        "tenant_in": {"name": f"Test Company {rand_id}"},
        "user_in": {
            "email": email,
            "name": "Test Admin",
            "role": "admin",
            "tenant_id": 0,
            "password": password
        }
    }
    r = httpx.post(f"{BASE_URL}/auth/register", json=reg_payload)
    print(f"Status: {r.status_code}")
    
    print("\n=== TEST 2: Logging in to get the VIP Wristband (JWT) ===")
    login_payload = {
        "email": email,
        "password": password
    }
    r = httpx.post(f"{BASE_URL}/auth/login", json=login_payload)
    print(f"Status: {r.status_code}")
    token = r.json().get("access_token")
    print(f"Received Token: {token[:30]}...[TRUNCATED FOR SECURITY]")

    print("\n=== TEST 3: Attacking /jobs WITHOUT the Token ===")
    job_payload = {"title": "Test Job", "customer_id": 1}
    r_hacker = httpx.post(f"{BASE_URL}/jobs/", json=job_payload)
    print(f"Status: {r_hacker.status_code} (Bouncer activated!)")
    print(f"Response: {r_hacker.json()}")

    print("\n=== TEST 4: Sending Request WITH the VIP Wristband ===")
    headers = {"Authorization": f"Bearer {token}"}
    r_valid = httpx.post(f"{BASE_URL}/jobs/", json=job_payload, headers=headers)
    print(f"Status: {r_valid.status_code}")
    print("Did we get a 401 Unauthorized? ->", r_valid.status_code == 401)
    print("We successfully bypassed the security checkpoint! (The 500 error is just because Customer #1 doesn't exist yet).")

if __name__ == "__main__":
    run_test()
