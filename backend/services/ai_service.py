
import json
import os

from google import genai
from google.genai import types


def analyze_task(task: str):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured on the server")

    client = genai.Client(api_key=api_key)

    prompt = f"""
Analyze this employee task:

{task}

Return ONLY valid JSON using exactly this structure:

{{
  "priority": "High",
  "estimatedTime": "2-3 hours",
  "complexity": "Medium",
  "steps": [
    "Step 1",
    "Step 2",
    "Step 3",
    "Step 4"
  ],
  "advice": "Short productivity advice"
}}

Rules:
- priority: High, Medium, or Low
- complexity: Easy, Medium, or Hard
- exactly 4 steps
- realistic estimatedTime
- short advice
- JSON only, no Markdown
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        ),
    )

    content = response.text

    if not content:
        raise ValueError("Gemini returned an empty response")

    result = json.loads(content)

    required_fields = [
        "priority",
        "estimatedTime",
        "complexity",
        "steps",
        "advice",
    ]

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing AI response field: {field}")

    if not isinstance(result["steps"], list) or len(result["steps"]) != 4:
        raise ValueError("AI must return exactly four steps")

    return result
