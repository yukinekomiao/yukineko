import app.db.sqlite as sl

def save_token_log(user_id,model,prompt,cache_hit,cache_miss,completion,total,tool_names,duration_ms):
    sql = """insert into token_logs (user_id,model,prompt_tokens,cache_hit_tokens,cache_miss_tokens,completion_tokens
             ,total_tokens,tool_names,duration_ms) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
    sl.insert(sql,(user_id,model,prompt,cache_hit,cache_miss,completion,total,tool_names,duration_ms))