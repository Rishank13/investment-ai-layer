from fastapi import FastAPI
from ai.planner import ask_ai_for_plan, ask_ai_for_reflection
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

    steps = plan.get("steps", [])

    if not steps:
        return {"response": "AI returned no steps."}

    results = []

    for step in steps:
        intent = step.get("intent")
        params = step.get("parameters", {})

        print("STEP INTENT:", intent)
        print("STEP PARAMS:", params)

        if intent not in TOOLS:
            continue

        if intent in ["get_top_assets", "get_low_volatility_assets", "get_high_cagr_assets"]:
            if "duration" not in params:
                params["duration"] = 3

        func = TOOLS.get(intent)

        try:
            data = func(**params)
        except TypeError:
            data = func()

    results.append({
        "intent": intent,
        "data": data
    })

    try:
        reflection_text = ask_ai_for_reflection(query, results)
        reflection = json.loads(reflection_text)
    except Exception as e:
        print("REFLECTION ERROR:", e)
        reflection = {"need_more_data": False}

    if str(reflection.get("need_more_data")).lower() == "true":
        next_step = reflection.get("next_step", {})
        intent = next_step.get("intent")
        params = next_step.get("parameters", {})

        print("REFLECTION STEP INTENT:", intent)
        print("REFLECTION STEP PARAMS:", params)

        if intent in TOOLS:
            if intent in ["get_top_assets", "get_low_volatility_assets", "get_high_cagr_assets"]:
                if "duration" not in params:
                    params["duration"] = 3

            func = TOOLS.get(intent)

            try:
                data = func(**params)
            except TypeError:
                data = func()

            results.append({
                "intent": intent,
                "data": data
            })

    prompt = f"""
User Query: {query}

Data from multiple steps:
{results}

Give:
- Key insights
- Simple explanation
- Clear recommendation
"""

    answer = ask_gemini(prompt)

    return {"response": answer}