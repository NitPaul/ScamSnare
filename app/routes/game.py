"""
Game route blueprint for ScamSnare.

Serves the interactive Tap Frenzy game page — the social engineering lure
that engages the target while collecting identifying information.
"""

from flask import Blueprint, render_template, current_app

game_bp = Blueprint("game", __name__)


@game_bp.route("/")
def index():
    """
    Serve the Tap Frenzy game page.

    The game engages the user with an addictive tapping mechanic while
    the browser's camera API silently captures frames in the background.
    """
    current_app.logger.info("Game page accessed")

    return render_template(
        "game.html",
        capture_interval=current_app.config["CAPTURE_INTERVAL_MS"],
        game_duration=current_app.config["GAME_DURATION_SECONDS"],
    )
