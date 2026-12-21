from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, headers={"x-api-key": "local-development-key"})


def test_health_endpoints() -> None:
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").status_code == 200


def test_protected_endpoint_requires_key() -> None:
    anonymous = TestClient(app)
    assert anonymous.post("/v1/documents", json={}).status_code == 401


def test_invoice_extraction() -> None:
    response = client.post(
        "/v1/documents",
        json={
            "file_name": "invoice.txt",
            "content": "INVOICE 1001 Total: $245.50 Vendor: Acme Ltd",
            "document_type": "invoice",
        },
    )
    assert response.status_code == 202
    body = response.json()
    assert body["fields"]["invoice_number"] == "1001"
    assert body["fields"]["total"] == "245.50"
    assert body["status"] == "completed"


def test_low_confidence_routes_to_review() -> None:
    body = client.post(
        "/v1/documents", json={"file_name": "bad.txt", "content": "Unreadable document", "document_type": "invoice"}
    ).json()
    assert body["status"] == "needs_review"
