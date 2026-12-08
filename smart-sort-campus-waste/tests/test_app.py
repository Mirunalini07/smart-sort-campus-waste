import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import create_app  # noqa: E402


@pytest.fixture
def client(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "t.db"), "TESTING": True,
                      "ADMIN_PASSWORD": "pw", "SECRET_KEY": "x"})
    return app.test_client()


def login(c):
    return c.post("/login", data={"password": "pw"}, follow_redirects=True)


def test_index_lists_bins(client):
    assert b"LIB-WET-01" in client.get("/").data


def test_guide_english_and_tamil(client):
    assert b"Wet waste" in client.get("/bin/LIB-WET-01").data
    assert "ஈரக் கழிவு".encode() in client.get("/bin/LIB-WET-01?lang=ta").data


def test_unknown_bin_404(client):
    assert client.get("/bin/NOPE").status_code == 404


def test_report_saved_and_visible_on_dashboard(client):
    r = client.post("/report", data={"bin_code": "LIB-WET-01", "status": "overflowing", "note": "test-note"})
    assert r.status_code == 302
    login(client)
    assert b"test-note" in client.get("/dashboard").data


def test_report_rejects_bad_input(client):
    assert client.post("/report", data={"bin_code": "NOPE", "status": "overflowing"}).status_code == 400
    assert client.post("/report", data={"bin_code": "LIB-WET-01", "status": "bogus"}).status_code == 400


def test_dashboard_requires_login(client):
    assert client.get("/dashboard").status_code == 302
    assert client.post("/login", data={"password": "bad"}).status_code == 200


def test_log_weight_validation(client):
    login(client)
    assert client.post("/log", data={"bin_code": "LIB-WET-01", "weight_kg": "2.5"}).status_code == 302
    assert client.post("/log", data={"bin_code": "LIB-WET-01", "weight_kg": "-1"}).status_code == 400
    assert client.post("/log", data={"bin_code": "LIB-WET-01", "weight_kg": "abc"}).status_code == 400


def test_resolve_removes_from_open_list(client):
    login(client)
    assert b"Full by lunch" in client.get("/dashboard").data
    client.post("/resolve/1")
    assert b"Full by lunch" not in client.get("/dashboard").data
