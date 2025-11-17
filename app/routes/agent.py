from fastapi import APIRouter
from app.models.schemas import AgentRequest
from app.services.agent import run_agent
 
router = APIRouter(prefix="/agent", tags=["Agent"])
 
@router.post("/")
def run(req: AgentRequest):
    return {"result": run_agent(req.task)}