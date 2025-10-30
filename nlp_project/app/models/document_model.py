from pydantic import BaseModel
from typing import List, Optional

class Chapter(BaseModel):
    title: str
    content: str

class Document(BaseModel):
    id: Optional[str]
    title: str
    chapter_count: int
    chapters: List[Chapter]
