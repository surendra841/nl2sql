import json

from src.schema import SCHEMA_TEXT
from src.config import QUERY_ROW_LIMIT
from src.services.llm_service import call_llm
from src.services.sql_validator import cleanup_sql

def generate_sql(question: str, route_info: dict) -> str:
    system_prompt = f"""
You are an expert PostgreSQL SQL generator.

Use only the schema below.

{SCHEMA_TEXT}

Rules:
- Return only SQL.
- Single SELECT statement only.
- No markdown.
- No explanation.
- Prefer explicit JOINs.
- Use LIMIT {QUERY_ROW_LIMIT} unless the question clearly asks for another limit.
- For revenue use orders.quantity * products.price.
- For month trend use DATE_TRUNC('month', orders.order_date).
- Never use INSERT, UPDATE, DELETE, DROP, ALTER, TRUNCATE.
"""
    user_prompt = f"""
Question:
{question}

Routing info:
{json.dumps(route_info)}
"""
    sql = call_llm(system_prompt, user_prompt, temperature=0)
    return cleanup_sql(sql)