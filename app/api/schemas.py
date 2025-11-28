from pydantic import BaseModel

class Appeal(BaseModel):
    title: str
    text: str