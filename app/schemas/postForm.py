from pydantic import BaseModel
class postForm(BaseModel):
    title: str
    content: str