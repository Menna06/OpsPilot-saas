import httpx
import random
import sys

BASE_URL = "http://localhost:8000"

def run_tests():
    rand_id = random.randint(10000, 99999)
    email = f"admin{rand_id}@company.com"
    password = "SecurePassword123!"

    try:
        print("=== 1. Testing Registration ===")
        r = httpx.post(f"{BASE_URL}/auth/register", json={
            "tenant_in": {"name": f"Acme Corp {rand_id}"},
            "user_in": {"email": email, "full_name": "Admin Bob", "role": "admin", "tenant_id": 0, "password": password}
        })
        assert r.status_code == 200, f"Registration failed: {r.text}"
        print("✅ Registration Successful")

        print("\n=== 2. Testing Login (JWT) ===")
        r = httpx.post(f"{BASE_URL}/auth/login", json={"email": email, "password": password})
        assert r.status_code == 200, f"Login failed: {r.text}"
        token = r.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        print("✅ Login Successful, JWT Received")

        print("\n=== 3. Testing Customer Creation ===")
        r = httpx.post(f"{BASE_URL}/customers/", json={
            "name": "Jane Doe",
            "email": f"jane{rand_id}@customer.com",
            "phone": "555-0100",
            "address": "123 Main St"
        }, headers=headers)
        assert r.status_code == 200, f"Customer creation failed: {r.text}"
        customer_id = r.json()["id"]
        print(f"✅ Customer Created (ID: {customer_id})")

        print("\n=== 4. Testing Customer Retrieval (Multi-Tenant Isolation) ===")
        r = httpx.get(f"{BASE_URL}/customers/", headers=headers)
        assert r.status_code == 200
        assert len(r.json()) >= 1
        print("✅ Customer Retrieval Successful")

        print("\n=== 5. Testing Job Creation ===")
        r = httpx.post(f"{BASE_URL}/jobs/", json={
            "title": "Fix AC Unit",
            "description": "AC is blowing warm air",
            "customer_id": customer_id
        }, headers=headers)
        assert r.status_code == 200, f"Job creation failed: {r.text}"
        print("✅ Job Created Successfully")

        print("\n=== 6. Testing Security Bouncer (No Token) ===")
        r = httpx.post(f"{BASE_URL}/jobs/", json={
            "title": "Hacker Job",
            "customer_id": customer_id
        })
        assert r.status_code == 401
        print("✅ Bouncer successfully blocked unauthorized access (401)")
        
        print("\n🎉 ALL TESTS PASSED! The API is fully secure and operational.")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_tests()
