import pandas as pd
from sqlalchemy import create_engine, text

from src.config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

def run_query(sql: str) -> pd.DataFrame:
    with engine.connect() as conn:
        return pd.read_sql(text(sql), conn)

def get_scalar(sql: str):
    with engine.connect() as conn:
        df = pd.read_sql(text(sql), conn)
    return df.iloc[0, 0]

def get_sidebar_metrics() -> dict:
    return {
        "orders": int(get_scalar("select count(*) from orders")),
        "customers": int(get_scalar("select count(*) from customers")),
        "products": int(get_scalar("select count(*) from products")),
        "revenue": float(
            get_scalar("""
                select coalesce(sum(o.quantity * p.price), 0)
                from orders o
                join products p on o.product_id = p.product_id
            """)
        ),
    }