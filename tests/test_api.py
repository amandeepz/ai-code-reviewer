
from fastapi.testclient import TestClient

import api


client = TestClient(api.app)


# ---------------- HEALTH CHECK ----------------

def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


# ---------------- SUCCESSFUL REVIEW ----------------

def test_review_endpoint_success(monkeypatch):

    # Mock the actual LLM pipeline.
    # This keeps the API unit test fast.
    def mock_analyze_code(code):

        return "Mock code review completed."

    monkeypatch.setattr(
        api,
        "analyze_code",
        mock_analyze_code
    )

    response = client.post(
        "/review",
        json={"code": "int main() { return 0; }"}
    )

    assert response.status_code == 200

    assert response.json() == {
        "report": "Mock code review completed."
    }


# ---------------- EMPTY INPUT VALIDATION ----------------

def test_empty_code_rejected():

    response = client.post(
        "/review",
        json={"code": ""}
    )

    assert response.status_code == 422


# ---------------- MISSING INPUT VALIDATION ----------------

def test_missing_code_rejected():

    response = client.post(
        "/review",
        json={}
    )

    assert response.status_code == 422


# ---------------- INTERNAL ERROR HANDLING ----------------

def test_review_failure(monkeypatch):

    def mock_analyze_code(code):

        raise RuntimeError("Simulated processing failure")

    monkeypatch.setattr(
        api,
        "analyze_code",
        mock_analyze_code
    )

    response = client.post(
        "/review",
        json={"code": "int main() { return 0; }"}
    )

    assert response.status_code == 500

    assert response.json()["detail"] == (
        "Code review could not be completed."
    )
