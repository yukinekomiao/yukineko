import logging
from logging.handlers import RotatingFileHandler
from app.config import b_path

def setup():
    log_dir = b_path / "logs"
    log_dir.mkdir(exist_ok=True)

    fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")

    console = logging.StreamHandler()
    console.setFormatter(fmt)

    file = RotatingFileHandler(
           log_dir / "app.log",
           maxBytes=5*1024*1024,
           backupCount=3,
           encoding="utf-8"
    )

    file.setFormatter(fmt)

    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.addHandler(console)
    root.addHandler(file)