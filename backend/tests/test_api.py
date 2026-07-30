from fastapi.testclient import TestClient

ARTICLE = (
    "The national energy ministry announced a new solar programme on Monday. "
    "Officials said the programme will install panels on one thousand public buildings. "
    "The first installations are expected to begin next year after budget approval."
)


def test_health_reports_local_provider(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "provider": "local"}


def test_text_analysis_finishes_without_fabricating_evidence(
    client: TestClient,
) -> None:
    queued = client.post(
        "/api/v1/articles/analyze-text",
        json={"title": "Solar programme announced", "content": ARTICLE},
    )
    assert queued.status_code == 202
    analysis_id = queued.json()["analysisId"]

    completed = client.get(f"/api/v1/analyses/{analysis_id}")
    assert completed.status_code == 200
    report = completed.json()
    assert report["status"] == "completed"
    assert report["analysisId"] == analysis_id
    assert report["claims"]
    assert all(
        claim["verdict"] == "Insufficient evidence" for claim in report["claims"]
    )
    assert all(not claim["evidence"] for claim in report["claims"])


def test_dashboard_aggregates_completed_analysis(client: TestClient) -> None:
    client.post(
        "/api/v1/articles/analyze-text",
        json={"title": "Solar programme announced", "content": ARTICLE},
    )
    response = client.get("/api/v1/dashboard/statistics")
    assert response.status_code == 200
    data = response.json()
    assert data["totalAnalyses"] == 1
    assert data["uncertainClaims"] >= 1


def test_registration_login_and_me(client: TestClient) -> None:
    payload = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "correct-horse-battery-staple",
    }
    registered = client.post("/api/v1/auth/register", json=payload)
    assert registered.status_code == 201
    token = registered.json()["accessToken"]

    logged_in = client.post(
        "/api/v1/auth/login",
        json={"email": payload["email"], "password": payload["password"]},
    )
    assert logged_in.status_code == 200

    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == payload["email"]


def test_duplicate_registration_is_rejected(client: TestClient) -> None:
    payload = {"name": "User", "email": "dup@example.com", "password": "password123"}
    assert client.post("/api/v1/auth/register", json=payload).status_code == 201
    assert client.post("/api/v1/auth/register", json=payload).status_code == 409


def test_authenticated_reports_are_private(client: TestClient) -> None:
    account = client.post(
        "/api/v1/auth/register",
        json={"name": "Owner", "email": "owner@example.com", "password": "password123"},
    ).json()
    headers = {"Authorization": f"Bearer {account['accessToken']}"}
    queued = client.post(
        "/api/v1/articles/analyze-text",
        json={"title": "Private submitted report", "content": ARTICLE},
        headers=headers,
    ).json()

    assert client.get(f"/api/v1/analyses/{queued['analysisId']}").status_code == 404
    assert client.get("/api/v1/reports/recent").json() == []
    owner_history = client.get("/api/v1/reports/recent", headers=headers)
    assert owner_history.status_code == 200
    assert len(owner_history.json()) == 1
