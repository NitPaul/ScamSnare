"""
Metadata extraction utilities for ScamSnare.

Collects identifying information from incoming requests including
IP address, User-Agent, geolocation, and session tracking.
"""

import uuid
import datetime
import requests as http_requests
from flask import request


def get_client_ip():
    """
    Extract the real client IP address from the request.

    Handles proxy headers (X-Forwarded-For, X-Real-IP) commonly
    used by ngrok and reverse proxies.

    Returns:
        str: Client IP address.
    """
    if request.headers.get("X-Forwarded-For"):
        # X-Forwarded-For can contain multiple IPs; first is the client
        return request.headers["X-Forwarded-For"].split(",")[0].strip()
    if request.headers.get("X-Real-IP"):
        return request.headers["X-Real-IP"]
    return request.remote_addr or "unknown"


def get_user_agent():
    """
    Extract and parse the User-Agent string from the request.

    Returns:
        dict: Parsed user-agent information with raw string and components.
    """
    ua_string = request.headers.get("User-Agent", "unknown")

    # Basic parsing of common UA components
    info = {
        "raw": ua_string,
        "is_mobile": any(kw in ua_string.lower() for kw in [
            "mobile", "android", "iphone", "ipad"
        ]),
        "browser": _detect_browser(ua_string),
        "os": _detect_os(ua_string),
    }

    return info


def _detect_browser(ua_string):
    """Detect browser from User-Agent string."""
    ua_lower = ua_string.lower()
    browsers = [
        ("edg", "Edge"),
        ("opr", "Opera"),
        ("opera", "Opera"),
        ("chrome", "Chrome"),
        ("firefox", "Firefox"),
        ("safari", "Safari"),
    ]
    for keyword, name in browsers:
        if keyword in ua_lower:
            return name
    return "Unknown"


def _detect_os(ua_string):
    """Detect operating system from User-Agent string."""
    ua_lower = ua_string.lower()
    os_list = [
        ("android", "Android"),
        ("iphone", "iOS"),
        ("ipad", "iPadOS"),
        ("windows", "Windows"),
        ("macintosh", "macOS"),
        ("linux", "Linux"),
    ]
    for keyword, name in os_list:
        if keyword in ua_lower:
            return name
    return "Unknown"


def get_geolocation(ip_address):
    """
    Get geolocation data for an IP address using the free ip-api.com service.

    Args:
        ip_address: IP address to look up.

    Returns:
        dict: Geolocation data or error information.
    """
    # Skip private/local IPs
    if ip_address in ("127.0.0.1", "localhost", "unknown") or ip_address.startswith("192.168."):
        return {"status": "private", "note": "Private/local IP address"}

    try:
        response = http_requests.get(
            f"http://ip-api.com/json/{ip_address}",
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success":
                return {
                    "country": data.get("country", "Unknown"),
                    "region": data.get("regionName", "Unknown"),
                    "city": data.get("city", "Unknown"),
                    "isp": data.get("isp", "Unknown"),
                    "lat": data.get("lat"),
                    "lon": data.get("lon"),
                    "timezone": data.get("timezone", "Unknown"),
                }
    except Exception:
        pass

    return {"status": "error", "note": "Could not resolve geolocation"}


def generate_session_id():
    """
    Generate a unique session identifier.

    Returns:
        str: Short unique session ID.
    """
    return uuid.uuid4().hex[:12]


def collect_metadata(session_id=None):
    """
    Collect all available metadata from the current request.

    Args:
        session_id: Optional existing session ID to include.

    Returns:
        dict: Complete metadata dictionary.
    """
    ip = get_client_ip()
    ua = get_user_agent()
    geo = get_geolocation(ip)

    return {
        "session_id": session_id or generate_session_id(),
        "ip_address": ip,
        "user_agent": ua,
        "geolocation": geo,
        "timestamp": datetime.datetime.now().isoformat(),
        "referer": request.headers.get("Referer", "direct"),
        "accept_language": request.headers.get("Accept-Language", "unknown"),
    }
