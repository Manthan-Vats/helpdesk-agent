from fastapi import FastAPI
from pydantic import BaseModel

from helpdesk.agent import ask

app = FastAPI(title="HR/IT helpdesk")


class Question(BaseModel):
    question: str


@app.post("/ask")
async def ask_endpoint(q: Question):
    return {"answer": await ask(q.question)}
