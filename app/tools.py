import logging
from app.services import postservice
log = logging.getLogger(__name__)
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
                "required":["post_id"]
            }
},
        {
            "type": "function",
            "function": {
                "name": "search_by_key",
                "description":"根据关键词模糊查询所有帖子中标题含有关键词或内容前100个字符含有关键词的帖子,并返回字典",
                "parameters": {
                    "type":"object",
                    "properties": {
                        "keywords":{
                            "type":"string",
                            "descrption":"查询帖子的关键词"
                        }
                    }
                },
                "required": ["keywords"]
            }
        }
]

TOOL_IMPL = {
    "get_post": lambda a: get_post(a["post_id"]),
    "search_by_key": lambda a: seachBykey(a["keywords"]),
}

def get_post(post_id)-> dict:
    log.info(f"ai调用了查询get_post,查询{post_id}的帖子")
    if not isinstance(post_id,int) or post_id<=0:
        return {"result": False,"msg":"post_id必须是正整数"}
    post = postservice.findPostContentById(post_id)
    if post is None:
        return {"result": False,"msg":"没有查询到帖子"}
    return  {"result": True,"data":{"title":post["title"],"content":post["content"]}}

def seachBykey(keywords):
    keywords = str(keywords)
    log.info(f"ai调用了seachBykey,查询了关于 {keywords} 的帖子")
    posts = postservice.search_posts(keywords)
    if len(posts)!=0:
       return {"result":True,"data":posts}
    return {"result": False,"msg":"没有查询到帖子"}