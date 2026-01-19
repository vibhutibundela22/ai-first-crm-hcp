
from fastapi import APIRouter
from agents.hcp_agent import run

router = APIRouter(prefix="/interactions")

@router.post("/chat")
def chat(payload: dict):
    return run(payload["message"])
