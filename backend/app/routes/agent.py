from typing import Annotated

from fastapi import APIRouter
from pydantic import BaseModel, StringConstraints

from app.services.agent_service import route_query

router = APIRouter(prefix="/agent", tags=["AI Agent"])

Query = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]


class AgentRequest(BaseModel):
    query: Query


@router.post("")
def ask_agent(request: AgentRequest):
    return {"response": route_query(request.query)}
