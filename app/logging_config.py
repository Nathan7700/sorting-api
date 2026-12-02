import json
import logging
import sys

from app import config

logger = logging.getLogger("sorting-api")


class JsonFormatter(logging.Formatter):
    """Formata cada log como uma linha JSON (log estruturado)."""

    def format(self, record):
        payload = {
            "time": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
            "level": record.levelname,
            "message": record.getMessage(),
        }
        payload.update(getattr(record, "fields", {}))
        return json.dumps(payload, ensure_ascii=False)


def setup_logging():
    if logger.handlers:  # evita handlers duplicados (ex.: uvicorn --reload)
        return
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logger.addHandler(handler)
    logger.setLevel(getattr(logging, config.LOG_LEVEL.upper(), logging.INFO))
    logger.propagate = False


def log_event(level, message, **fields):
    """Ex.: log_event(logging.INFO, "requisição", route="/sort", algorithm="quick")"""
    logger.log(level, message, extra={"fields": fields})
