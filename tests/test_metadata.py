"""Tests for metadata extraction utilities."""

import pytest

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.utils.metadata import (
    generate_session_id,
    _detect_browser,
    _detect_os,
)


class TestSessionId:
    """Tests for session ID generation."""

    def test_generates_string(self):
        """Session ID should be a string."""
        sid = generate_session_id()
        assert isinstance(sid, str)

    def test_correct_length(self):
        """Session ID should be 12 characters."""
        sid = generate_session_id()
        assert len(sid) == 12

    def test_unique(self):
        """Each session ID should be unique."""
        ids = {generate_session_id() for _ in range(100)}
        assert len(ids) == 100


class TestBrowserDetection:
    """Tests for browser detection from User-Agent."""

    @pytest.mark.parametrize("ua,expected", [
        ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0", "Chrome"),
        ("Mozilla/5.0 (iPhone; CPU) Safari/605.1.15", "Safari"),
        ("Mozilla/5.0 (Windows NT 10.0; rv:109.0) Firefox/120.0", "Firefox"),
        ("Mozilla/5.0 (Windows NT 10.0) Edg/120.0", "Edge"),
        ("", "Unknown"),
    ])
    def test_detect_browser(self, ua, expected):
        """Should correctly identify browsers."""
        assert _detect_browser(ua) == expected


class TestOSDetection:
    """Tests for OS detection from User-Agent."""

    @pytest.mark.parametrize("ua,expected", [
        ("Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Windows"),
        ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)", "macOS"),
        ("Mozilla/5.0 (Linux; Android 13)", "Android"),
        ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0)", "iOS"),
        ("", "Unknown"),
    ])
    def test_detect_os(self, ua, expected):
        """Should correctly identify operating systems."""
        assert _detect_os(ua) == expected
