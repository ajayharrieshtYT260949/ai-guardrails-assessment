
from fastapi import FastAPI
from pydantic import BaseModel

from input_guard import check_input


app = FastAPI(
    title="AI Guardrails - Input Guard",
    description="Validate and sanitize user input before LLM processing.",
    version="1.0.0",
)


class InputRequest(BaseModel):
    text: str


@app.get("/")
def root():
    return {
        "message": "AI Input Guard API is running"
    }


@app.post("/check-input")
def validate_input(request: InputRequest):
    return check_input(request.text)
