import json
import os

from google import genai
from google.genai import types


def _get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured on the server")

    return genai.Client(api_key=api_key)


def _generate_json(prompt: str):
    client = _get_client()
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        ),
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return json.loads(response.text)


def analyze_task(task: str):
    prompt = f"""
Analyze this employee task:

{task}

Return ONLY valid JSON using exactly this structure:
{{
  "priority": "High",
  "estimatedTime": "2-3 hours",
  "complexity": "Medium",
  "steps": ["Step 1", "Step 2", "Step 3", "Step 4"],
  "advice": "Short productivity advice"
}}

Rules:
- priority: Critical, High, Medium, or Low
- complexity: Easy, Medium, or Hard
- exactly 4 steps
- realistic estimatedTime
- short advice
- JSON only, no Markdown
"""

    result = _generate_json(prompt)
    required_fields = ["priority", "estimatedTime", "complexity", "steps", "advice"]

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing AI response field: {field}")

    if not isinstance(result["steps"], list) or len(result["steps"]) != 4:
        raise ValueError("AI must return exactly four steps")

    return result


def prioritize_tasks(tasks: list[dict]):
    if not tasks:
        raise ValueError("At least one pending task is required")

    task_data = json.dumps(tasks, ensure_ascii=False)
    prompt = f"""
You are an evidence-based work-planning assistant. Rank these pending tasks
from the most important to start first to the least urgent.

TASKS (use these records as the only source of task facts):
{task_data}

Evaluate each task using:
1. Deadline urgency and whether it is overdue.
2. Business/customer impact stated or reasonably implied by its description.
3. Existing priority selected by the user.
4. Dependencies explicitly mentioned in the task details.
5. Estimated effort and whether a short task can be completed between larger tasks.
6. Workload and deadline conflicts across the complete list.

Return ONLY valid JSON with this exact structure:
{{
  "summary": "Short explanation of the overall ordering",
  "ranked_tasks": [
    {{
      "task_id": 1,
      "rank": 1,
      "priority": "Critical",
      "estimated_time": "About 2 hours",
      "reason": "Specific explanation tied to the supplied task data",
      "recommended_action": "The next practical action",
      "schedule_note": "Scheduling suggestion"
    }}
  ],
  "deadline_conflicts": ["Explain any genuine overlap or impossible deadline; otherwise return an empty array"],
  "assumptions": ["Mention missing information that limits confidence"]
}}

Rules:
- Include every supplied task exactly once; do not invent task IDs.
- priority must be Critical, High, Medium, or Low.
- Sort ranked_tasks by rank ascending, starting at 1.
- Do not invent deadlines, dependencies, business impact, or working hours.
- If a task has no due date or impact information, say so in assumptions or its reason.
- Distinguish the user's saved priority from your recommended priority.
- Estimated time must be labelled as an estimate, not a known fact.
- Explain why each task is placed above the next where possible.
- Do not claim to change, reorder, or update tasks in the database.
- JSON only, no Markdown.
"""

    result = _generate_json(prompt)
    ranked = result.get("ranked_tasks")

    if not isinstance(ranked, list) or len(ranked) != len(tasks):
        raise ValueError("AI must return one ranking for every supplied task")

    valid_ids = {task["id"] for task in tasks}
    returned_ids = [item.get("task_id") for item in ranked]

    if set(returned_ids) != valid_ids or len(returned_ids) != len(set(returned_ids)):
        raise ValueError("AI returned missing, duplicate, or unknown task IDs")

    return result
