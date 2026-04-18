from src.schema import SCHEMA_TEXT
from src.config import QUERY_ROW_LIMIT
from src.services.llm_service import call_llm
from src.services.sql_validator import cleanup_sql

def review_sql(question: str, candidate_sql: str) -> str:
    system_prompt = f"""
You are a SQL review agent.

Schema:
{SCHEMA_TEXT}

Task:
Review the SQL and fix it if needed.

Rules:
- Return only corrected SQL.
- Single SELECT statement only.
- No markdown.
- No explanation.
- Keep the business meaning same.
- Ensure PostgreSQL syntax.
- Ensure correct joins across customers, products, and orders.
- Use LIMIT {QUERY_ROW_LIMIT} if needed.
"""
    user_prompt = f"""
Question:
{question}

Candidate SQL:
{candidate_sql}
"""
    reviewed_sql = call_llm(system_prompt, user_prompt, temperature=0)
    return cleanup_sql(reviewed_sql)