from fastapi import FastAPI
from pydantic import BaseModel

from input_guard import check_input

app = FastAPI(
    title="AI Guardrails - Task 3 Input Guard",
    description="Validates user input, detects prompt injection and masks PII.",
    version="1.0.0",
)


class InputRequest(BaseModel):
    text: str


@app.get("/")
def root():
    return {"message": "Task 3 Input Guard API is running"}


@app.post("/check-input")
def validate_input(request: InputRequest):
    return check_input(request.text)