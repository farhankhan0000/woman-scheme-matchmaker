from pydantic import BaseModel,Field

class Conversation(BaseModel):
    title: str=Field(min_length=3)