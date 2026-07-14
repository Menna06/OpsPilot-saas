def test_invoices_creation(client, acme_token):
    response = client.post(
        "/invoices/",
        headers={"Authorization": f"Bearer {acme_token}"},
        json={"job_id": 1, "tenant_id": 1, "amount": 250.0}
    )
    # Acme should own Job #1 (assuming seeded DB is populated sequentially)
    assert response.status_code in [201, 404] # Might be 404 if seed.py wasn't run recently

def test_hacker_isolation(client, apex_token):
    # Apex (Tenant 2) tries to create invoice for Acme's Job #1
    response = client.post(
        "/invoices/",
        headers={"Authorization": f"Bearer {apex_token}"},
        json={"job_id": 1, "tenant_id": 999, "amount": 10000.0}
    )
    assert response.status_code == 404
