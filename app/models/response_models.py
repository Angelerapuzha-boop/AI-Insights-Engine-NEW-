from pydantic import BaseModel
from typing import List, Optional

class Title(BaseModel):
    text: str
    confidence: float

class AnalyzeResponse(BaseModel):
    request_id: str
    titles: List[Title]
    summary: Optional[str] = None