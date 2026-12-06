import app.db.sqlite as sl

def top_by_play(limit=10):
    sql="select * from b站 ORDER BY 播放量 DESC LIMIT ? "
    return sl.query(sql,(limit,))