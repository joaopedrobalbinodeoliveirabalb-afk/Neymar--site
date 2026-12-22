import os
import random
from collections import defaultdict
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Neymar Jr. Mini Games API", version="1.0.0")

allowed_origins = [
    "https://neymar-jr-site.onrender.com",
    "http://localhost:3000",
    "http://127.0.0.1:5500",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

totals = defaultdict(lambda: {"shots": 0, "goals": 0, "saves": 0})

class PenaltyShot(BaseModel):
    direction: str = Field(pattern="^(left|center|right)$")

@app.get("/")
def root():
    return {"name": "Neymar Jr. API", "status": "online"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/penalty")
def penalty(payload: PenaltyShot):
    goalkeeper = random.choice(["left", "center", "right"])
    goal = payload.direction != goalkeeper
    totals["global"]["shots"] += 1
    totals["global"]["goals" if goal else "saves"] += 1
    return {
        "direction": payload.direction,
        "goalkeeper": goalkeeper,
        "goal": goal,
        "message": "GOOOL!" if goal else "DEFESA DO GOLEIRO!",
        "stats": totals["global"],
    }

@app.get("/api/stats")
def stats():
    return totals["global"]
