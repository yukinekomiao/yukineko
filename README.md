# Yukineko

一个自己写的个人论坛。注册、登录、发帖、看帖。

边学边搭的，所以每层都拆得比较细，方便以后换东西。

## 能做什么

- 注册 / 登录（同页切换）
- 发帖（标题 + 正文）
- 主页看帖子列表
- 点进去看详情
- 退出登录

## 技术栈

| 东西 | 用的什么 | 为什么 |
| --- | --- | --- |
| Web 框架 | FastAPI | 自带参数校验和接口文档 |
| 模板 | Jinja2 | 页面由服务端渲染，不用写一套前端 |
| 数据库 | SQLite | 一个文件，零配置，够现在用 |
| 登录状态 | JWT + httpOnly Cookie | 服务端不用存 session，JS 也读不到密钥 |
| 密码 | bcrypt | 自动加盐，故意算得慢 |

## 结构

```
new_b/
├─ app/
│  ├─ config.py          路径、端口、常量
│  ├─ main.py            入口：创建 app、挂路由
│  ├─ auth.py            签发 token、验证 token、取当前用户
│  ├─ security.py        密码哈希与校验
│  ├─ exceptions.py      统一校验错误的样子
│  ├─ db/sqlite.py       连接、跑 SQL
│  ├─ services/          业务逻辑（不认识 HTTP）
│  ├─ routes/            收请求、给响应
│  ├─ schemas/           接口的数据结构
│  ├─ templates/         HTML
│  └─ static/            CSS / JS
├─ data/                 数据库文件（不进仓库）
└─ requirements.txt
```

规矩：`services` 不碰 cookie 和状态码，`routes` 不写 SQL。

## 跑起来

```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

在 `.env` 里放一个密钥：

```
SECRET_KEY=随便一串很长的随机字符
```

生成一个：

```
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

启动：

```
uvicorn app.main:app --reload
```

打开 http://127.0.0.1:8000

第一次跑要先建表，见 `app/sqlcaozuo.py`。

## 已知限制

- 还没部署，只在本地跑
- 没有测试
- 没有分页，帖子多了会慢
- SQLite 不适合多人同时写，以后要换
