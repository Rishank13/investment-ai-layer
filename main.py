from fastapi import FastAPI
from ai.planner import ask_ai_for_plan
from ai.reasoner import ask_gemini
import json

app = FastAPI()

from tools.tools import (
    get_top_assets,
    get_low_volatility_assets,
    get_high_cagr_assets,
    get_consistent_assets
)

TOOLS = {
    "get_top_assets": get_top_assets,
    "get_low_volatility_assets": get_low_volatility_assets,
    "get_high_cagr_assets": get_high_cagr_assets,
    "get_consistent_assets": get_consistent_assets
}

@app.get("/ask")
def ask(query: str):
    plan_text = ask_ai_for_plan(query)

    if not plan_text:
        return {"response": "AI service unavailable."}

    print("PLAN TEXT:", plan_text)

    try:
        plan = json.loads(plan_text)
    except Exception as e:
        print("JSON ERROR:", e)
        return {"response": "AI failed to understand request."}

    intent = plan.get("intent")
    params = plan.get("parameters", {})

    print("INTENT:", intent)
    print("PARAMS:", params)

    if intent not in TOOLS:
        return {"response": "AI selected unknown action."}

    if intent in ["get_top_assets", "get_low_volatility_assets", "get_high_cagr_assets"]:
        if "duration" not in params:
            params["duration"] = 3

    func = TOOLS.get(intent)

    try:
        data = func(**params)
    except TypeError:
        data = func()

    prompt = f"""
User Query: {query}

Data:
{data}

Give:
- Key insights
- Simple explanation
- Clear recommendation
"""

    answer = ask_gemini(prompt)

    return {"response": answer}