import os
from pathlib import Path
from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=ROOT / ".env")


MONGO_URL = os.getenv("MONGO_URL", "")
MONGO_DB = os.getenv("MONGO_DB", "chatdb")


APP_TITLE = "FastAPI Chat + MongoDB Atlas (Refatorado)"
APP_VERSION = "1.0.0"


CORS_ORIGINS = ["*"]
CORS_CREDENTIALS = True
CORS_METHODS = ["*"]
CORS_HEADERS = ["*"]


MAX_USERNAME_LENGTH = 50
MAX_CONTENT_LENGTH = 1000
DEFAULT_MESSAGE_LIMIT = 20
MAX_MESSAGE_LIMIT = 100

