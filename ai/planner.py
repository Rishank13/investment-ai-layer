import google.genai as genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def ask_ai_for_plan(query: str):
    prompt = f"""
You are an AI financial assistant.

Your job is to decide which tool to use.

Available tools:

1. get_top_assets(duration)
   - Use when user asks for "best", "top", "overall"

2. get_low_volatility_assets(duration)
   - Use when user asks for "safe", "low risk", "less volatile"

3. get_high_cagr_assets(duration)
   - Use when user asks for "high returns", "growth", "maximum profit"

4. get_consistent_assets()
   - Use when user asks for "stable", "consistent", "reliable"

Duration values:
1 = short term
2 = medium term
3 = long term

Always include required parameters.
For duration-based tools, ALWAYS provide duration.

Return ONLY JSON:
{{
  "intent": "...",
  "parameters": {{ }}
}}

User Query: {query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return response.text