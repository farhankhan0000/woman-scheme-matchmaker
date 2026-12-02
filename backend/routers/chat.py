
from pydantic import BaseModel, Field

class Messages(BaseModel):
    role: str=Field(min_length=3)
    content: str