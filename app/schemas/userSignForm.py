from pydantic import BaseModel,Field,field_validator
import re

class userSignForm(BaseModel):
    username: str =Field(min_length=3,max_length=10,pattern=r"^[A-Z0-9a-z_]+$")
    password: str =Field(min_length=8,max_length=12)

@field_validator("password")
@classmethod
def check_password(cls,v: str) ->str:
    if not re.search(r"[a-z]",v):
        raise ValueError("密码要有小写字母")
    if not re.search(r"[A-Z]",v):
        raise ValueError("密码要有大写字母")
    if not re.search(r"\d",v):
        raise ValueError("密码要有数字")
    if not re.fullmatch(r"[a-zA-Z0-9]+",v):
        raise ValueError("密码只能有字母数字")
    