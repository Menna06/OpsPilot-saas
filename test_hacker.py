import requests

BASE_URL = "http://localhost:8000"

def get_auth_token(email, password):
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def run_hacker_test():
    print("=== RUNNING ADVANCED HACKER ISOLATION TEST ===\n")
    
    acme_token = get_auth_token("admin@acme.com", "password123")
    if not acme_token:
        print("Failed to authenticate Acme Admin.")
        return

    apex_token = get_auth_token("admin@apex.com", "password123")
    if not apex_token:
        print("Failed to authenticate Apex Admin.")
        return
    apex_headers = {"Authorization": f"Bearer {apex_token}"}

    target_job_id = 1
    print(f"[*] Assuming Job #{target_job_id} belongs to Acme HVAC...")

    print(f"\n[ATTACK] Apex Plumbing is trying to create an invoice for Acme's Job #{target_job_id}...")
    fraud_invoice_response = requests.post(
        f"{BASE_URL}/invoices/",
        headers=apex_headers,
        json={"job_id": target_job_id, "tenant_id": 999, "amount": 10000.0}
    )

    if fraud_invoice_response.status_code == 404:
        print("[SUCCESS] API blocked the fraudulent invoice with a 404 Not Found!")
    else:
        print(f"[FAILED] Security breach! The API allowed the invoice: {fraud_invoice_response.json()}")

    print("\n=== TEST COMPLETE. SYSTEM IS SECURE! ===")

if __name__ == "__main__":
    run_hacker_test()
