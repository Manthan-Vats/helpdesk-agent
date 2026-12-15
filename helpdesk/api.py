from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from helpdesk.agent import ask

app = FastAPI(title="HR/IT helpdesk")


class Question(BaseModel):
    question: str


@app.post("/ask")
async def ask_endpoint(q: Question):
    try:
        return {"answer": await ask(q.question)}
    except RuntimeError as e:
        raise HTTPException(503, str(e))
