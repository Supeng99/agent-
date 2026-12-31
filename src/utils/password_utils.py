import bcrypt



def hash_password(plain_password: str) -> str:
    """
    对明文密码进行哈希处理
    """
    return bcrypt.hashpw(
        plain_password.encode("utf-8"),
        bcrypt.gensalt(), # 生成随机盐值
    ).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证明文密码是否与哈希密码匹配
    """
    """
    对明文密码进行哈希处理
    """
    """
    对哈希密码进行验证
    """
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
