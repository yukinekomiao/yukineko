from openai import OpenAI
from app.config import DEEPSEEK_KEY,DEEPSEEK_URL
from app.tools import Tools,TOOL_IMPL
from app.services import tokenService
import json
import time
client = OpenAI(api_key=DEEPSEEK_KEY,base_url=DEEPSEEK_URL)

def record_usage(user_id,resp,tool_name,duration_ms):
    u= resp.usage
    tokenService.save_token_log(user_id,resp.model,u.prompt_tokens,
                                getattr(u,"prompt_cache_hit_tokens",0) or 0,
                                getattr(u,"prompt_cache_miss_tokens",0) or 0,
                                u.completion_tokens,u.total_tokens,tool_name,duration_ms) 


def run(user_id,question: str,system: str ,max_steps: int=8)-> str:
    messages = [
        {"role":"system","content":"回答用纯文本，不要用 Markdown 符号（**、#、>、-）,也不要把id透露给用户。"+system},
        {"role":"user","content": question}
        ]
    
    for _ in range(max_steps):
        start = time.perf_counter()
        resp = client.chat.completions.create(
            model = "deepseek-flash",
            messages= messages,
            tools=Tools,
        )
        end = time.perf_counter()
        duration_ms = int((end-start)*1000)
        msg = resp.choices[0].message
        messages.append(msg.model_dump())

        tool_names = []
        if not msg.tool_calls:
            record_usage(user_id,resp,",".join(tool_names),duration_ms)
            return {"result":True,"data":msg.content}
        for call in msg.tool_calls:
            tool_names.append(call.function.name)
            args = json.loads(call.function.arguments)
            fn = TOOL_IMPL.get(call.function.name)
            if fn is None:
                return {"result": False,"msg": "没有这个工具"}
            result = fn(args)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result,ensure_ascii=False)
            })
        
        record_usage(user_id,resp,",".join(tool_names),duration_ms)
    return {"result":False,"msg":"抱歉我没想出答案！"}