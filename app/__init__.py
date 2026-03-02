"""
ScamSnare — Cybersecurity Awareness & Scammer Identification Tool

A Flask-based application that demonstrates social engineering concepts
by deploying an interactive game lure that captures identifying information
of online scammers and harassers.
"""

import os
from flask import Flask

from .config import Config


def create_app(config_class=Config):
    """
    Application factory for ScamSnare Flask app.

    Args:
        config_class: Configuration class to use. Defaults to Config.

    Returns:
        Configured Flask application instance.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure required directories exist
    os.makedirs(app.config["CAPTURE_DIR"], exist_ok=True)
    os.makedirs(app.config["LOG_DIR"], exist_ok=True)

    # Register blueprints
    from .routes.game import game_bp
    from .routes.capture import capture_bp
    from .routes.dashboard import dashboard_bp

    app.register_blueprint(game_bp)
    app.register_blueprint(capture_bp)
    app.register_blueprint(dashboard_bp)

    # Set up logging
    from .utils.logger import setup_logging
    setup_logging(app)

    app.logger.info("ScamSnare application initialized")

    return app
