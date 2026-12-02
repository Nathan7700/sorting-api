import os

APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
MAX_LIST_SIZE = int(os.getenv("MAX_LIST_SIZE", "10000"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
WARN_LIST_SIZE = int(os.getenv("WARN_LIST_SIZE", "1000"))
