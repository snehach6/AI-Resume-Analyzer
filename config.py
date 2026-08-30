import os
from dotenv import load_dotenv

# Load environment variables from .env file if present
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-secret")
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", os.environ.get("OPENAI_API_KEY", ""))

    # Use SQLite for now (no MySQL setup needed)
    SQLALCHEMY_DATABASE_URI = "sqlite:///site.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    ALLOWED_EXTENSIONS = {"pdf"}

    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
