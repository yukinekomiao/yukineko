from pydantic import BaseModel,Field,ConfigDict,field_validator
class postForm(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str=Field(max_length=60)
    content: str
    img_name: str | None = None

    @field_validator("title","content")
    @classmethod
    def not_empty(cls,v: str)->str:
        if not v:
            raise ValueError("不能为空")
        return v