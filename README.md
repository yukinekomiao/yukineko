# B 站排行榜（新版）

把 B 站排行榜的播放量数据用网页展示出来。

分层的，各管一摊：

| 文件 | 干什么 |
| --- | --- |
| `app/config.py` | 路径、常量。别处不许写死路径 |
| `app/db/sqlite.py` | 拿连接、跑 SQL |
| `app/services/ranking.py` | 业务：取哪些、怎么排 |
| `app/routes/pages.py` | 收请求、交给模板 |
| `app/templates/index.html` | 页面长相 |
| `app/main.py` | 组装，入口 |

## 跑起来

先激活虚拟环境（在上一级 `b站数据` 目录里）：

```
.venv\Scripts\activate
cd new_b
```

装依赖（只需要第一次）：

```
pip install -r requirements.txt
```

启动：

```
uvicorn app.main:app --reload
```

然后浏览器打开 http://127.0.0.1:8000

## 数据

页面读 `data/b_data.db` 里的 `b站` 表。
这个库不进仓库，得自己从老项目 `../b站数据1/b_data.db` 复制一份过来。
