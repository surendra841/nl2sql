import os
from dotenv import load_dotenv

load_dotenv()

APP_TITLE = "Autonomous NL2SQL & Analytics Engine"
APP_SUBTITLE = "Ask questions in plain English. Get SQL, charts, and insights."

MODEL_NAME = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

DB_USER = os.getenv("DB_USER", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "postgres")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

MAX_SQL_RETRIES = 2
QUERY_ROW_LIMIT = 20