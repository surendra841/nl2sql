import re
import sqlglot
from sqlglot import exp

def cleanup_sql(sql: str) -> str:
    sql = sql.strip()
    sql = re.sub(r"^```sql", "", sql, flags=re.IGNORECASE).strip()
    sql = re.sub(r"^```", "", sql).strip()
    sql = re.sub(r"```$", "", sql).strip()
    return sql.rstrip(";")

def validate_sql(sql: str):
    try:
        parsed = sqlglot.parse(sql, read="postgres")
    except Exception as e:
        return False, f"SQL parse failed: {e}"

    if len(parsed) != 1:
        return False, "Only one SQL statement is allowed."

    stmt = parsed[0]

    if not isinstance(stmt, exp.Select):
        return False, "Only SELECT queries are allowed."

    banned_nodes = tuple(
        x for x in [
            getattr(exp, "Insert", None),
            getattr(exp, "Update", None),
            getattr(exp, "Delete", None),
            getattr(exp, "Drop", None),
            getattr(exp, "Alter", None),
            getattr(exp, "Create", None),
            getattr(exp, "Command", None),
            getattr(exp, "Merge", None),
            getattr(exp, "Copy", None),
        ]
        if x is not None
    )

    for node in stmt.walk():
        if isinstance(node, banned_nodes):
            return False, f"Blocked SQL operation: {type(node).__name__}"

    return True, "Valid SQL"