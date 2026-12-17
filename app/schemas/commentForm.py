from pydantic import BaseModel
class commentForm(BaseModel):
    post_id: int
    content: str
    parent_id: int | None = None