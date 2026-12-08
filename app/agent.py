from app.services import postservice
import logging
from openai import OpenAI
from app.config import DEEPSEEK_KEY,DEEPSEEK_URL
import json

client = OpenAI(api_key=DEEPSEEK_KEY,base_url=DEEPSEEK_URL)
log = logging.getLogger(__name__)
def get_post(post_id)-> dict:
    log.info(f"ai调用了查询get_post,查询{post_id}的帖子")
    if not isinstance(post_id,int) or post_id<=0:
        return {"result": False,"msg":"post_id必须是正整数"}
    post = postservice.findPostContentById(post_id)
    if post is None:
        return {"result": False,"msg":"没有查询到帖子"}
    return  {"result": True,"data":{"title":post["title"],"content":post["content"]}}

Tools = [{
            "type": "function",
            "function": {
                "name": "get_post",
                "description": "根据帖子的id查询帖子详情读取标题、内容等,返回字典",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "post_id":{
                            "type":"integer",
                            "description": "帖子的id",
                        }
                    }
                },
                "requered":["post_id"]
            }
}]

def run(question: str,system: str = "你是一个资深的帖子总结师，你可以用精短的话语总结出一个帖子的精要内容",max_steps: int=8)-> str:
    messages = [
        {"role":"system","content": system},
        {"role":"user","content": question}
        ]
    
    for _ in range(max_steps):
        resp = client.chat.completions.create(
            model = "deepseek-chat",
            messages= messages,
            tools=Tools,
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump())

        if not msg.tool_calls:
            return msg.content

        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            if call.function.name == "get_post":
                result = get_post(args["post_id"])
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result,ensure_ascii=False)
            })