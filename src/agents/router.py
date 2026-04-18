import json

from src.services.llm_service import call_llm

def route_question(question: str) -> dict:
    system_prompt = """
You are a routing agent for an NL2SQL analytics app.

Return valid JSON only.
No markdown.
No explanation.

Output keys:
- intent: one of ["revenue","trend","customer","product","operations","general"]
- needs_chart: boolean
- chart_preference: one of ["bar","line","pie","table"]
- grain: one of ["none","day","month","category","customer_segment","channel","payment_method"]
"""
    user_prompt = f"Question: {question}"

    raw = call_llm(system_prompt, user_prompt, temperature=0)

    try:
        return json.loads(raw)
    except Exception:
        return {
            "intent": "general",
            "needs_chart": True,
            "chart_preference": "bar",
            "grain": "none",
        }