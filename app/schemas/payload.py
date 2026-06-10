from pydantic import BaseModel
from typing import List

class IngestResponse(BaseModel):
    status: str
    chunks_saved: int

class AskRequest(BaseModel):
    query: str

class AskResponse(BaseModel):
    answer: str
    sources: List[str]