from pydantic import BaseModel
from typing import Dict, Any

class ConversationState(BaseModel):
    step: str | None = None
    data: Dict[str, Any] = {}
    next: str | None = None
    
    
class DemoUserInput(BaseModel):
    question: str