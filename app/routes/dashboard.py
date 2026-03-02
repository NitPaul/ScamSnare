"""
Dashboard route blueprint for ScamSnare.

Provides an admin panel to view captured sessions, screenshots,
and collected metadata. Protected by a simple token-based auth.
"""

import os
import json
import glob
import shutil
from flask import (
    Blueprint, render_template, current_app,
    request, redirect, url_for, session, jsonify
)

dashboard_bp = Blueprint("dashboard", __name__)


def require_admin(f):
    """Decorator to require admin authentication for pages (redirects to login)."""
    from functools import wraps

    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("is_admin"):
            return redirect(url_for("dashboard.login"))
        return f(*args, **kwargs)
    return decorated


def require_admin_api(f):
    """Decorator to require admin authentication for API endpoints (returns JSON 401)."""
    from functools import wraps

    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("is_admin"):
            return jsonify({"error": "unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated


@dashboard_bp.route("/dashboard/login", methods=["GET", "POST"])
def login():
    """Admin login page."""
    error = None
    if request.method == "POST":
        token = request.form.get("token", "")
        if token == current_app.config["ADMIN_TOKEN"]:
            session["is_admin"] = True
            current_app.logger.info("Admin logged in")
            return redirect(url_for("dashboard.dashboard"))
        else:
            error = "Invalid access token"
            current_app.logger.warning("Failed admin login attempt")

    return render_template("login.html", error=error)


@dashboard_bp.route("/dashboard/logout")
def logout():
    """Admin logout."""
    session.pop("is_admin", None)
    return redirect(url_for("dashboard.login"))


@dashboard_bp.route("/dashboard")
@require_admin
def dashboard():
    """Render the admin dashboard page."""
    return render_template("dashboard.html")


@dashboard_bp.route("/api/sessions")
@require_admin_api
def get_sessions():
    """
    API endpoint returning all captured sessions as JSON.

    Each session includes metadata, capture count, and thumbnail paths.
    """
    capture_dir = current_app.config["CAPTURE_DIR"]
    sessions_list = []

    if not os.path.exists(capture_dir):
        return jsonify({"sessions": [], "total": 0})

    for dir_name in sorted(os.listdir(capture_dir), reverse=True):
        dir_path = os.path.join(capture_dir, dir_name)
        if not os.path.isdir(dir_path):
            continue

        meta_file = os.path.join(dir_path, "metadata.json")
        metadata = {}
        if os.path.exists(meta_file):
            try:
                with open(meta_file, "r") as f:
                    metadata = json.load(f)
            except (json.JSONDecodeError, IOError):
                metadata = {"error": "corrupt metadata"}

        # Count captures and get first image as thumbnail
        captures = sorted(glob.glob(os.path.join(dir_path, "*.jpg")))
        thumbnail = None
        if captures:
            thumbnail = f"/api/capture-image/{dir_name}/{os.path.basename(captures[0])}"

        sessions_list.append({
            "session_id": dir_name,
            "metadata": metadata,
            "capture_count": len(captures),
            "thumbnail": thumbnail,
            "captures": [
                f"/api/capture-image/{dir_name}/{os.path.basename(c)}"
                for c in captures
            ]
        })

    return jsonify({"sessions": sessions_list, "total": len(sessions_list)})


@dashboard_bp.route("/api/capture-image/<session_id>/<filename>")
@require_admin_api
def serve_capture(session_id, filename):
    """Serve a captured image file."""
    from flask import send_from_directory
    capture_dir = os.path.join(
        current_app.config["CAPTURE_DIR"],
        session_id
    )
    return send_from_directory(capture_dir, filename)


@dashboard_bp.route("/api/sessions/<session_id>", methods=["DELETE"])
@require_admin_api
def delete_session(session_id):
    """
    Delete an entire captured session (all images + metadata).

    Args:
        session_id: The session directory name to delete.
    """
    capture_dir = current_app.config["CAPTURE_DIR"]
    session_path = os.path.join(capture_dir, session_id)

    # Security: prevent path traversal
    real_capture = os.path.realpath(capture_dir)
    real_session = os.path.realpath(session_path)
    if not real_session.startswith(real_capture):
        return jsonify({"error": "invalid session ID"}), 400

    if not os.path.isdir(session_path):
        return jsonify({"error": "session not found"}), 404

    try:
        shutil.rmtree(session_path)
        current_app.logger.info(f"Session deleted: {session_id}")
        return jsonify({"status": "deleted", "session_id": session_id})
    except Exception as e:
        current_app.logger.error(f"Delete error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@dashboard_bp.route("/api/sessions/<session_id>/captures/<filename>", methods=["DELETE"])
@require_admin_api
def delete_capture(session_id, filename):
    """
    Delete a single captured image from a session.

    Args:
        session_id: The session directory name.
        filename: The image filename to delete.
    """
    capture_dir = current_app.config["CAPTURE_DIR"]
    file_path = os.path.join(capture_dir, session_id, filename)

    # Security: prevent path traversal
    real_capture = os.path.realpath(capture_dir)
    real_file = os.path.realpath(file_path)
    if not real_file.startswith(real_capture):
        return jsonify({"error": "invalid path"}), 400

    if not os.path.isfile(file_path):
        return jsonify({"error": "file not found"}), 404

    try:
        os.remove(file_path)
        current_app.logger.info(f"Capture deleted: {session_id}/{filename}")
        return jsonify({"status": "deleted", "file": filename})
    except Exception as e:
        current_app.logger.error(f"Delete error: {str(e)}")
        return jsonify({"error": str(e)}), 500
