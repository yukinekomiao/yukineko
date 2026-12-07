from openai import OpenAI
from app.config import DEEPSEEK_KEY
from app.services import postservice
print(postservice.summarize_post(4))
print(postservice.summarize_post(999))
