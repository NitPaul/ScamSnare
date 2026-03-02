"""
Capture route blueprint for ScamSnare.

Handles incoming screenshot uploads, score tracking, and metadata
collection from game sessions.
"""

import os
import json
import base64
import datetime
from flask import Blueprint, request, current_app, session

from ..utils.metadata import collect_metadata, generate_session_id

capture_bp = Blueprint("capture", __name__)


@capture_bp.before_request
def ensure_session():
    """Ensure each visitor has a unique session ID."""
    if "sid" not in session:
        session["sid"] = generate_session_id()


@capture_bp.route("/api/capture", methods=["POST"])
def upload_capture():
    """
    Receive and save a base64-encoded camera frame.

    The frame is saved to a session-specific subdirectory within
    the captures directory. Metadata is collected on first capture.
    """
    try:
        sid = session.get("sid", generate_session_id())
        capture_dir = current_app.config["CAPTURE_DIR"]
        session_dir = os.path.join(capture_dir, sid)
        os.makedirs(session_dir, exist_ok=True)

        # Save metadata on first capture
        meta_file = os.path.join(session_dir, "metadata.json")
        if not os.path.exists(meta_file):
            metadata = collect_metadata(session_id=sid)
            with open(meta_file, "w") as f:
                json.dump(metadata, f, indent=2)
            current_app.logger.info(
                f"New session: {sid} | IP: {metadata['ip_address']} | "
                f"Browser: {metadata['user_agent']['browser']} | "
                f"OS: {metadata['user_agent']['os']}"
            )

        # Decode and save the image
        data = request.data
        if b"," in data:
            image_data = data.split(b",")[1]
        else:
            image_data = data

        image_bytes = base64.b64decode(image_data)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"{timestamp}.jpg"
        filepath = os.path.join(session_dir, filename)

        with open(filepath, "wb") as f:
            f.write(image_bytes)

        current_app.logger.debug(f"Capture saved: {sid}/{filename}")
        return {"status": "ok", "file": filename}, 200

    except Exception as e:
        current_app.logger.error(f"Capture error: {str(e)}")
        return {"status": "error", "message": str(e)}, 400


@capture_bp.route("/api/score", methods=["POST"])
def receive_score():
    """
    Receive and log the player's game score.

    Scores are appended to the session's metadata file for tracking.
    """
    try:
        sid = session.get("sid", "unknown")
        score = request.data.decode("utf-8")

        current_app.logger.info(f"Score received: {score} | Session: {sid}")

        # Update session metadata with score
        capture_dir = current_app.config["CAPTURE_DIR"]
        session_dir = os.path.join(capture_dir, sid)
        meta_file = os.path.join(session_dir, "metadata.json")

        if os.path.exists(meta_file):
            with open(meta_file, "r") as f:
                metadata = json.load(f)

            metadata["last_score"] = int(score) if score.isdigit() else score
            metadata["score_updated_at"] = datetime.datetime.now().isoformat()

            with open(meta_file, "w") as f:
                json.dump(metadata, f, indent=2)

        return {"status": "ok", "score": score}, 200

    except Exception as e:
        current_app.logger.error(f"Score error: {str(e)}")
        return {"status": "error"}, 400
