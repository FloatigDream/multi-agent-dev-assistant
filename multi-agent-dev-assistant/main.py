from fastapi import FastAPI
from pydantic import BaseModel
import os

from agents import planner, frontend, backend, devops, reviewer

app = FastAPI()


class TaskRequest(BaseModel):
    task: str


def save_output(filename, content):
    os.makedirs("outputs", exist_ok=True)
    with open(f"outputs/{filename}", "w", encoding="utf-8") as f:
        f.write(content)


@app.post("/generate")
def generate(req: TaskRequest):
    task = req.task

    plan = planner.run(task)
    save_output("plan.md", plan)

    frontend_code = frontend.run(task)
    save_output("frontend.md", frontend_code)

    backend_code = backend.run(task)
    save_output("backend.md", backend_code)

    deploy_code = devops.run(task)
    save_output("deploy.md", deploy_code)

    review = reviewer.run(frontend_code + "\n" + backend_code + "\n" + deploy_code)
    save_output("review.md", review)

    return {
        "message": "success",
        "files": [
            "plan.md",
            "frontend.md",
            "backend.md",
            "deploy.md",
            "review.md"
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
