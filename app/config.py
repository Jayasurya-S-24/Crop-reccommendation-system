import os
from dotenv import load_dotenv

load_dotenv()

raw_db_url = os.getenv("DATABASE_URL")
if raw_db_url and "Zeus@PSQL" in raw_db_url:
    raw_db_url = raw_db_url.replace("Zeus@PSQL", "Zeus%40PSQL")

if raw_db_url and raw_db_url.startswith("postgres://"):
    raw_db_url = raw_db_url.replace("postgres://", "postgresql://", 1)

db_uri = raw_db_url or "sqlite:///crop_recommendation.db"

if raw_db_url and raw_db_url.startswith("postgresql"):
    try:
        from sqlalchemy import create_engine
        engine = create_engine(raw_db_url)
        conn = engine.connect()
        conn.close()
        engine.dispose()
    except Exception:
        db_uri = "sqlite:///crop_recommendation.db"


class Config:
    # Flask
    SECRET_KEY = os.getenv(
        "FLASK_SECRET_KEY",
        "development-secret-key-change-this"
    )

    # Database
    SQLALCHEMY_DATABASE_URI = db_uri

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT
    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        "development-jwt-secret-key-change-this"
    )

    # JSON
    JSON_SORT_KEYS = False

    # Chatbot
    CHATBOT_API_URL = os.getenv("CHATBOT_API_URL")
    CHATBOT_API_KEY = os.getenv("CHATBOT_API_KEY")
    CHATBOT_MODEL = os.getenv("CHATBOT_MODEL", "gpt-4o-mini")