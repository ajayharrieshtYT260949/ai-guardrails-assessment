from fastapi import FastAPI
from pydantic import BaseModel

from output_guard import check_output

app = FastAPI(title="Task 4 - Output Guard Duplicate")


class OutputRequest(BaseModel):
    text: str


@app.get("/")
def root():
    return {"message": "Task 4 Output Guard API is running"}


@app.post("/check-output")
def validate_output(request: OutputRequest):
    return check_output(request.text)