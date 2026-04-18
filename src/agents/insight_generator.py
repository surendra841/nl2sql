import json
import pandas as pd

from src.services.llm_service import call_llm

def generate_insight(question: str, df: pd.DataFrame) -> str:
    preview = df.head(10).to_dict(orient="records")

    system_prompt = """
You are a BI insight agent.

Write a short business summary in simple English.
Return 3 concise bullet points.
Do not invent facts not present in the result.
"""
    user_prompt = f"""
Question:
{question}

Sample result rows:
{json.dumps(preview, default=str)}
"""
    return call_llm(system_prompt, user_prompt, temperature=0.3)