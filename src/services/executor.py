from typing import List, Tuple

import pandas as pd
from sqlalchemy.exc import SQLAlchemyError

from src.config import MAX_SQL_RETRIES
from src.db import run_query
from src.services.sql_validator import validate_sql
from src.agents.sql_fixer import fix_sql

def execute_with_retries(question: str, sql: str) -> Tuple[str, pd.DataFrame, List[str]]:
    attempts = [sql]
    current_sql = sql

    for _ in range(MAX_SQL_RETRIES + 1):
        is_valid, message = validate_sql(current_sql)
        if not is_valid:
            current_sql = fix_sql(question, current_sql, message)
            attempts.append(current_sql)
            continue

        try:
            df = run_query(current_sql)
            return current_sql, df, attempts
        except SQLAlchemyError as e:
            current_sql = fix_sql(question, current_sql, str(e))
            attempts.append(current_sql)

    raise RuntimeError("SQL failed after self-correction attempts.")