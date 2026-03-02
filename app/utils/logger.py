"""
Logging configuration for ScamSnare.

Provides structured logging to both console and log files
with configurable log levels.
"""

import os
import logging
from logging.handlers import RotatingFileHandler


def setup_logging(app):
    """
    Configure application logging with console and file handlers.

    Args:
        app: Flask application instance.
    """
    log_dir = app.config.get("LOG_DIR", "logs")
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(log_dir, "scamsnare.log")
    log_level = logging.DEBUG if app.config.get("DEBUG") else logging.INFO

    # File handler with rotation (5 MB max, keep 3 backups)
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=5 * 1024 * 1024,
        backupCount=3
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
    ))

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(logging.Formatter(
        "\033[36m[%(asctime)s]\033[0m %(levelname)s: %(message)s",
        datefmt="%H:%M:%S"
    ))

    # Apply to Flask app logger
    app.logger.setLevel(log_level)
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)

    # Suppress default Flask/Werkzeug noise in production
    if not app.config.get("DEBUG"):
        logging.getLogger("werkzeug").setLevel(logging.WARNING)
