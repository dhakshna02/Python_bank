"""
logger_config.py — Centralized logging setup for Mavericks Bank.

Call setup_logging() once at application startup (main.py).
Logs go to both console (WARNING+) and a rotating file (DEBUG+).
"""

import logging
import logging.handlers
import os
from datetime import datetime


LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
LOG_FILE = os.path.join(LOG_DIR, "maverick_bank.log")

# Format: timestamp | level | module | message
_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)-30s | %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def setup_logging(debug: bool = False) -> None:
    """
    Configure root logger with:
      - RotatingFileHandler  → logs/maverick_bank.log  (DEBUG+, 5 MB × 3 backups)
      - StreamHandler        → console                  (WARNING+ normally, DEBUG if debug=True)
    """
    os.makedirs(LOG_DIR, exist_ok=True)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(_FORMAT, datefmt=_DATE_FORMAT)

    # ── File handler ─────────────────────────────────────────────────
    file_handler = logging.handlers.RotatingFileHandler(
        LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # ── Console handler ───────────────────────────────────────────────
    # console_handler = logging.StreamHandler()
    # console_handler.setLevel(logging.DEBUG if debug else logging.WARNING)
    # console_handler.setFormatter(formatter)

    # Avoid adding duplicate handlers on re-import
    if not root_logger.handlers:
        root_logger.addHandler(file_handler)
       # root_logger.addHandler(console_handler)

    startup_logger = logging.getLogger("maverick_bank.startup")
    startup_logger.info(
        "=== Mavericks Bank started at %s | log file: %s ===",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        LOG_FILE,
    )
