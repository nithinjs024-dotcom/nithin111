import os
from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from . import engine

MAX_CHARS = 6000
app = FastAPI(title="BriefReady")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class Override(BaseModel):
    key: str
    quote: str = ""
    item: str = ""
    source: str = "Client reply"


class AnalyseIn(BaseModel):
    text: str
    overrides: List[Override] = []


class MergeIn(AnalyseIn):
    reply: str


def check(s, name):
    if not s.strip():
        raise HTTPException(400, f"The {name} is empty. Paste some text first.")
    if len(s) > MAX_CHARS:
        raise HTTPException(400, f"The {name} is over {MAX_CHARS} characters. Shorten it and try again.")


@app.post("/api/analyse")
def analyse(b: AnalyseIn):
    check(b.text, "request")
    return {**engine.analyse(b.text, [o.dict() for o in b.overrides]),
            "ai_used": bool(os.environ.get("ANTHROPIC_API_KEY"))}


@app.post("/api/merge-reply")
def merge_reply(b: MergeIn):
    check(b.text, "request"); check(b.reply, "reply")
    return engine.merge(b.text, b.reply, [o.dict() for o in b.overrides])


@app.get("/api/health")
def health():
    return {"ok": True}


app.mount("/", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "..", "static"), html=True), name="static")
