"""Demo scenario e2e: register, policy, FNOL with documents, AI analysis with citations,
human approval gate, handler approval, notification, audit chain, analytics, AI trace."""
import io
from conftest import login


def test_demo_scenario_end_to_end(client):
    # 1. Register a new customer and verify email
    r = client.post("/api/v1/auth/register", json={"email": "demo.customer@example.test",
                                                   "password": "Password123!", "full_name": "Demo Customer"})
    assert r.status_code == 201, r.text
    client.post("/api/v1/auth/verify-email", json={"token": r.json()["dev_verification_token"]})
    cust, _ = login(client, "demo.customer@example.test", "Password123!")

    # 2. Create a motor policy (new customer has no seeded policy)
    r = client.post("/api/v1/policies", headers=cust,
                    json={"product": "motor", "premium": 720, "excess": 250, "sum_insured": 25000,
                          "start_date": "2026-01-01", "end_date": "2027-01-01"})
    assert r.status_code == 201, r.text
    policy = r.json()
    assert client.get("/api/v1/customer/dashboard", headers=cust).json()["summary"]["policy_count"] == 1

    # 3. Report accident claim (FNOL)
    r = client.post("/api/v1/claims", headers=cust,
                    json={"policy_id": policy["id"], "claim_type": "motor_accident",
                          "incident_date": "2026-12-17", "location": "London",
                          "description": "Car collision accident, front bumper and panel damage, repair needed at garage. Third party details exchanged.",
                          "estimated_amount": 1800})
    assert r.status_code == 201, r.text
    claim = r.json()
    assert claim["status"] == "submitted"

    # 4. Upload documents: photo bytes, police report, repair estimate
    jpeg = b"\xff\xd8\xff\xe0" + b"\x00" * 200 + b"\xff\xd9"
    r = client.post(f"/api/v1/claims/{claim['id']}/documents", headers=cust,
                    files={"file": ("damage-photo.jpg", io.BytesIO(jpeg), "image/jpeg")})
    assert r.status_code == 201, r.text
    r = client.post(f"/api/v1/claims/{claim['id']}/documents", headers=cust,
                    files={"file": ("police-report.txt",
                                    io.BytesIO(b"Police report. Crime reference SYN-999. Officer attended collision scene."),
                                    "text/plain")})
    assert r.status_code == 201 and r.json()["classification"] == "police_report"
    r = client.post(f"/api/v1/claims/{claim['id']}/documents", headers=cust,
                    files={"file": ("repair-estimate.txt",
                                    io.BytesIO(b"Garage repair estimate. Bumper repair and panel work. Total GBP 1800."),
                                    "text/plain")})
    assert r.status_code == 201 and r.json()["classification"] == "repair_estimate"
    docs = client.get(f"/api/v1/claims/{claim['id']}/documents", headers=cust).json()["items"]
    assert len(docs) == 3

    # 5. Handler runs AI analysis: RAG citations, risk signals, recommendation, approval gate
    handler, _ = login(client, "claims@example.test")
    r = client.post("/api/v1/ai/analyse", headers=handler, json={"claim_id": claim["id"]})
    assert r.status_code == 200, r.text
    analysis = r.json()
    assert analysis["citations"], "expected RAG citations"
    assert "likely_covered" in analysis["output"]["recommendation"]
    assert analysis["approval_id"], "policy engine gate must create a human approval item"
    run_id = analysis["run_id"]

    # approval is in the queue, claim not yet approved by AI alone
    queue = client.get("/api/v1/ai/approvals", headers=handler, params={"status": "pending"}).json()["items"]
    assert any(a["id"] == analysis["approval_id"] for a in queue)
    assert client.get(f"/api/v1/claims/{claim['id']}", headers=cust).json()["status"] == "submitted"

    # 6. Human handler approves
    r = client.post(f"/api/v1/ai/approvals/{analysis['approval_id']}/decision", headers=handler,
                    json={"approval_id": analysis["approval_id"], "decision": "approve",
                          "note": "Evidence complete, clause supports cover"})
    assert r.status_code == 200, r.text
    assert r.json()["status"] == "approved"

    # 7. Status updated, customer notified
    updated = client.get(f"/api/v1/claims/{claim['id']}", headers=cust).json()
    assert updated["status"] == "settlement"
    assert updated["approved_amount"] == 1800
    notifs = client.get("/api/v1/notifications", headers=cust).json()["items"]
    assert any("approved" in (n["title"] + n["body"]).lower() for n in notifs)

    # 8. Audit trail contains a valid hash chain
    auditor, _ = login(client, "auditor@example.test")
    verify = client.get("/api/v1/audit/verify", headers=auditor).json()
    assert verify["valid"] is True and verify["checked"] > 10
    events = client.get("/api/v1/audit/events", headers=auditor, params={"action": "ai"}).json()["items"]
    assert events

    # 9. Analytics pipeline refresh produces real warehouse metrics
    data, _ = login(client, "data@example.test")
    r = client.post("/api/v1/data/pipelines/refresh", headers=data)
    assert r.status_code == 200 and r.json()["metrics_written"] > 0
    overview = client.get("/api/v1/analytics/overview", headers=data).json()
    assert any(m["metric"] == "claims_total" and m["value"] > 0 for m in overview["metrics"])

    # 10. AI trace recorded with tools, retrieval, context
    trace = client.get(f"/api/v1/ai/runs/{run_id}", headers=handler).json()
    assert trace["trace_id"] == analysis["trace_id"]
    assert trace["tools_called"] and trace["retrieval"]
    assert trace["context_trace"]["included"]
    assert trace["provider"] == "local" and trace["cost"] == 0
