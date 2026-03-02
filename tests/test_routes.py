"""Tests for ScamSnare route handlers."""

import os
import json
import tempfile
import shutil
import pytest

# Ensure we can import the app
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from app.config import TestConfig


@pytest.fixture
def app():
    """Create application for testing."""
    # Use a temp directory for captures
    test_capture_dir = tempfile.mkdtemp()
    test_log_dir = tempfile.mkdtemp()

    TestConfig.CAPTURE_DIR = test_capture_dir
    TestConfig.LOG_DIR = test_log_dir

    app = create_app(TestConfig)
    app.config["TESTING"] = True

    yield app

    # Cleanup
    shutil.rmtree(test_capture_dir, ignore_errors=True)
    shutil.rmtree(test_log_dir, ignore_errors=True)


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


class TestGameRoutes:
    """Tests for the game page."""

    def test_game_page_returns_200(self, client):
        """Game page should return HTTP 200."""
        response = client.get("/")
        assert response.status_code == 200

    def test_game_page_contains_tap_frenzy(self, client):
        """Game page should contain the Tap Frenzy title."""
        response = client.get("/")
        assert b"TAP FRENZY" in response.data

    def test_game_page_contains_capture_script(self, client):
        """Game page should include the camera capture logic."""
        response = client.get("/")
        assert b"initCapture" in response.data

    def test_game_page_contains_score_endpoint(self, client):
        """Game page should reference the score API."""
        response = client.get("/")
        assert b"/api/score" in response.data


class TestCaptureRoutes:
    """Tests for the capture endpoints."""

    def test_score_endpoint_accepts_post(self, client):
        """Score endpoint should accept POST requests."""
        response = client.post("/api/score", data="42")
        assert response.status_code == 200

    def test_score_endpoint_returns_json(self, client):
        """Score endpoint should return JSON response."""
        response = client.post("/api/score", data="10")
        data = json.loads(response.data)
        assert data["status"] == "ok"

    def test_capture_endpoint_saves_image(self, client, app):
        """Capture endpoint should save image files."""
        # Create a minimal base64 JPEG
        import base64
        # 1x1 white pixel JPEG
        pixel = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
        b64_data = b"data:image/jpeg;base64," + base64.b64encode(pixel)

        response = client.post("/api/capture", data=b64_data)
        assert response.status_code == 200

        # Check that files were created in the capture directory
        capture_dir = app.config["CAPTURE_DIR"]
        session_dirs = [d for d in os.listdir(capture_dir)
                        if os.path.isdir(os.path.join(capture_dir, d))]
        assert len(session_dirs) > 0

    def test_capture_creates_metadata(self, client, app):
        """First capture should create a metadata.json file."""
        import base64
        pixel = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
        b64_data = b"data:image/jpeg;base64," + base64.b64encode(pixel)

        client.post("/api/capture", data=b64_data)

        capture_dir = app.config["CAPTURE_DIR"]
        session_dirs = os.listdir(capture_dir)

        found_metadata = False
        for sd in session_dirs:
            meta_path = os.path.join(capture_dir, sd, "metadata.json")
            if os.path.exists(meta_path):
                found_metadata = True
                with open(meta_path) as f:
                    meta = json.load(f)
                assert "ip_address" in meta
                assert "user_agent" in meta
                assert "timestamp" in meta
                break

        assert found_metadata, "No metadata.json found in any session directory"


class TestDashboardRoutes:
    """Tests for the admin dashboard."""

    def test_dashboard_requires_auth(self, client):
        """Dashboard should redirect unauthenticated users."""
        response = client.get("/dashboard")
        assert response.status_code == 302  # Redirect to login

    def test_login_page_loads(self, client):
        """Login page should return HTTP 200."""
        response = client.get("/dashboard/login")
        assert response.status_code == 200
        assert b"SCAMSNARE" in response.data

    def test_login_with_correct_token(self, client):
        """Login with correct token should redirect to dashboard."""
        response = client.post("/dashboard/login", data={
            "token": "admin"  # Default TestConfig token
        }, follow_redirects=False)
        assert response.status_code == 302

    def test_login_with_wrong_token(self, client):
        """Login with wrong token should show error."""
        response = client.post("/dashboard/login", data={
            "token": "wrong-token"
        })
        assert response.status_code == 200
        assert b"Invalid" in response.data
