from pathlib import Path
import os
from dotenv import load_dotenv
# 根目录
b_path=Path(__file__).resolve().parent.parent
# 数据库目录
data_dir = b_path / "data"
# 数据库配置
data_db = data_dir / "b_data.db"
# excel表目录
excel_path = b_path / "excel"
# 图片目录
pic_path = b_path / "pic"
#页面位置
templates_dir = b_path / "app" / "templates"
#css、js地址
static_dir = b_path / "app" / "static"
#每页多少条
PAGE_SIZE = 10

load_dotenv(b_path / ".env")
SECRET_KEY = os.getenv("SECRET_KEY")
DEEPSEEK_KEY = os.getenv("DEEPSEEK_KEY")
DEEPSEEK_URL = "https://api.deepseek.com/v1"

# MySQL 配置
MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DB = os.getenv("MYSQL_DB", "yukineko")
# 地址
HOST = "127.0.0.1"
# 端口
PORT = 8000