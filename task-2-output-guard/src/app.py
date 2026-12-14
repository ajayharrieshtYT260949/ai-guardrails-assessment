from fastapi import FastAPI
from pydantic import BaseModel

from agent import run_agent

app = FastAPI(
    title="AI Guardrails - Output Guard",
    description="Protects agent responses from unsafe output and tool injection.",
    version="1.0.0",
)


class AskRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "AI Output Guard API is running"}


@app.post("/ask")
def ask(request: AskRequest):
    return run_agent(request.question)