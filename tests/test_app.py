"""API tests for the TicketFlow demo app (no Elastic/OTel backend needed).

Run: pip install -r app/requirements.txt pytest httpx && pytest tests -q
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
os.environ.setdefault("SIMULATE_LATENCY", "false")

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402

client = TestClient(main.app)


def test_root_service_info():
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "running"
    assert body["endpoints"]["health"] == "/health"


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_list_events():
    r = client.get("/api/events")
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == len(body["events"]) == len(main.EVENTS)
    assert body["total_available_tickets"] == sum(
        e["available_tickets"] for e in body["events"]
    )


def test_get_event_includes_tickets():
    r = client.get("/api/events/1")
    assert r.status_code == 200
    body = r.json()
    assert body["event_id"] == 1
    assert all(t["event_id"] == 1 for t in body["tickets"])


def test_get_unknown_event_404():
    assert client.get("/api/events/9999").status_code == 404


def test_get_ticket():
    r = client.get("/api/tickets/101")
    assert r.status_code == 200
    body = r.json()
    assert body["ticket_id"] == 101
    assert body["event_name"]  # joined from EVENTS


def test_get_unknown_ticket_404():
    assert client.get("/api/tickets/9999").status_code == 404
