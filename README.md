# Yukineko

一个动漫主题的个人社区论坛，用 FastAPI + MySQL 从零搭建，已部署上线。

线上地址：http://8.137.185.227

## 功能

- 注册 / 登录（JWT + httpOnly Cookie，密码 bcrypt 加盐）
- 发帖：标题、正文、图片上传
- 主页：帖子列表、关键词搜索、分页
- 帖子详情：评论、楼中楼回复
- 我的帖子 / 回复我的
- AI 助手
  - 帖子详情页「AI 摘要」
  - 主页浮窗对话：模型自主调用工具（搜索帖子、读取帖子内容）后作答
  - 每轮调用的 token 用量写入 `token_logs`（输入 / 输出 / 缓存命中 / 耗时 / 用到的工具）
- 自定义 404 页面、favicon、移动端适配

## 技术栈

| 层 | 选型 | 说明 |
| --- | --- | --- |
| Web 框架 | FastAPI | 参数校验、依赖注入 |
| 页面 | Jinja2 服务端渲染 | 不写前端工程 |
| 数据库 | MySQL 8.4（Docker） | InnoDB、utf8mb4、外键 |
| 数据访问 | pymysql + 手写 SQL | 不套 ORM，SQL 全部可见 |
| 登录 | JWT + httpOnly Cookie | 服务端不存 session，JS 读不到 token |
| 密码 | bcrypt | 自动加盐，慢哈希 |
| 大模型 | DeepSeek API（openai SDK） | 手写 agent 循环，不依赖 agent 框架 |
| 部署 | 阿里云轻量 Ubuntu 24.04 + systemd + Docker | |

## 结构

```
new_b/
├─ app/
│  ├─ config.py          路径、端口、MySQL / 大模型配置（从 .env 读取）
│  ├─ main.py            入口：创建 app、挂路由、异常处理、静态目录
│  ├─ auth.py            JWT 签发与验证、current_user 依赖
│  ├─ exceptions.py      统一错误响应；未登录访问页面时 303 跳登录
│  ├─ agent.py           手写 agent 循环 + token 记账
│  ├─ tools.py           agent 可用工具与 JSON Schema
│  ├─ logging_conf.py    日志配置
│  ├─ db/sqlite.py       数据库连接与 query / insert（历史遗留名字，现在是 pymysql）
│  ├─ services/          业务逻辑：user / post / token
│  ├─ routes/            路由：indexPage / postPage / userPage / ask
│  ├─ schemas/           Pydantic 请求模型
│  ├─ templates/         Jinja2 模板
│  └─ static/            CSS / JS / favicon
├─ schema.sql            建表 SQL
├─ yukineko.service      systemd 服务文件
├─ requirements.txt
└─ .env                  环境变量（不入库）
```

分层约定：`services` 不碰 cookie 和状态码，`routes` 不写 SQL。

## 本地运行

1. 起 MySQL（Docker）：

   ```
   docker run -d --name yukineko-mysql \
     -e MYSQL_ROOT_PASSWORD=你的密码 \
     -p 127.0.0.1:3306:3306 \
     -v yukineko-mysql-data:/var/lib/mysql \
     mysql:8.4
   ```

2. 建库建表：

   ```
   docker exec yukineko-mysql mysql -uroot -p你的密码 -e "create database if not exists yukineko default charset utf8mb4;"
   docker exec -i yukineko-mysql mysql -uroot -p你的密码 yukineko < schema.sql
   ```

3. Python 环境：

   ```
   py -3.12 -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. 在 `.env` 里配置：

   ```
   SECRET_KEY=...
   DEEPSEEK_KEY=...
   MYSQL_HOST=127.0.0.1
   MYSQL_PORT=3306
   MYSQL_USER=root
   MYSQL_PASSWORD=...
   MYSQL_DB=yukineko
   ```

5. 启动：

   ```
   uvicorn app.main:app --reload
   ```

   打开 http://127.0.0.1:8000

## 设计取舍

- **手写 SQL 而不上 ORM**：SQL 透明，换库时只改 `app/db/` 一层。
- **服务端渲染而不上前端框架**：小项目不需要构建链，页面直接由模板渲染。
- **手写 agent 循环而不上框架**：最多 8 步的 `while` 循环，工具定义和消息流转全程可控；每轮调用的 usage 都能记下来。

## 已知限制

- 没有自动化测试
- 没有用户资料编辑和头像
- token 账本已入库，还没有展示页面
- AI 对话没有限流
