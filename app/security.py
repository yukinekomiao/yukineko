import bcrypt


def hash_password(password: str)-> str: 
    """密码加哈希"""
    return bcrypt.hashpw(password.encode("UTF-8"),bcrypt.gensalt()).decode("UTF-8")

def verify_password(password: str, hashed: str) -> bool:
    """拿用户输入的密码，和库里存的那串 hash 比对"""
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8"),
    )