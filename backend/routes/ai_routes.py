from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from services.ai_service import analyze_task, prioritize_tasks

router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"]
)


class TaskAnalysisRequest(BaseModel):
    task: str


class TaskForPrioritization(BaseModel):
    id: int
    title: str
    description: Optional[str] = ""
    priority: str = "Medium"
    status: str = "Todo"
    due_date: Optional[str] = None


class PrioritizeTasksRequest(BaseModel):
    tasks: list[TaskForPrioritization]


@router.post("/analyze")
def analyze_task_route(request: TaskAnalysisRequest):
    try:
        return analyze_task(request.task)
    except Exception as error:
        print("AI Error:", error)
        raise HTTPException(
            status_code=500,
            detail="AI analysis failed"
        )


@router.post("/prioritize")
def prioritize_tasks_route(request: PrioritizeTasksRequest):
    try:
        pending_tasks = [
            task.model_dump()
            for task in request.tasks
            if task.status.lower() not in {"completed", "done"}
        ]

        if not pending_tasks:
            raise HTTPException(
                status_code=400,
                detail="There are no pending tasks to prioritize"
            )

        result = prioritize_tasks(pending_tasks)
        titles = {task["id"]: task["title"] for task in pending_tasks}

        for item in result["ranked_tasks"]:
            item["title"] = titles[item["task_id"]]

        return result

    except HTTPException:
        raise
    except Exception as error:
        print("AI Prioritization Error:", error)
        raise HTTPException(
            status_code=500,
            detail="Unable to prioritize tasks right now"
        )
