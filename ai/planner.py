import google.genai as genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def ask_ai_for_plan(query: str):
    prompt = f"""
You are an AI financial assistant.

Your job is to decide which tool(s) to use.

Available tools:

1. get_top_assets(duration)
2. get_low_volatility_assets(duration)
3. get_high_cagr_assets(duration)
4. get_consistent_assets()

Duration values:
1 = short term
2 = medium term
3 = long term

Rules:
- Always return at least one step
- You may return multiple steps if needed
- For duration-based tools, ALWAYS include duration
- Use multiple steps for comparison or refinement queries

Return ONLY JSON:
{{
  "steps": [
    {{
      "intent": "...",
      "parameters": {{ }}
    }}
  ]
}}

User Query: {query}
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return response.text

def ask_ai_for_reflection(query: str, results):
    reflection_prompt = f"""
User Query: {query}

Data so far:
{results}

Available tools:
- get_top_assets(duration)
- get_low_volatility_assets(duration)
- get_high_cagr_assets(duration)
- get_consistent_assets()

Decide:
- Do we need more data?

Rules:
- Use ONLY the tools listed
- Do NOT invent new intents

Return ONLY JSON:
{{
  "need_more_data": true/false,
  "next_step": {{
    "intent": "...",
    "parameters": {{ }}
  }}
}}
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=reflection_prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return response.text