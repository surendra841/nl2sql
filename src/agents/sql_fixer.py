from src.schema import SCHEMA_TEXT
from src.services.llm_service import call_llm
from src.services.sql_validator import cleanup_sql

def fix_sql(question: str, bad_sql: str, error_message: str) -> str:
    system_prompt = f"""
You are a SQL self-correction agent.

Schema:
{SCHEMA_TEXT}

Task:
Fix the SQL using the error message.

Rules:
- Return only corrected SQL.
- Single SELECT statement only.
- PostgreSQL syntax only.
- No markdown.
- No explanation.
- Keep original business intent unchanged.
"""
    user_prompt = f"""
Question:
{question}

Bad SQL:
{bad_sql}

Error:
{error_message}
"""
    fixed_sql = call_llm(system_prompt, user_prompt, temperature=0)
    return cleanup_sql(fixed_sql)