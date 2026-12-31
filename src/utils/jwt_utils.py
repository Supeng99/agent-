from datetime import datetime,timedelta, timezone
from typing import Any
import jwt

SECRET_KEY ="4084b32c091dc5ea5f14c100085ec747f629b5052bab26381a077b2b67cf5158"
ALGORITHM = "HS256"


from fastapi.security import OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


# 编写JWT ，创建一个令牌，登入成功后，把用户的信息传递过来，生成的令牌以后发送给前端
# 前端每次请求都需要携带自己的授权令牌
def encode_jwt(payload: dict) -> str:
    payload_copy: dict = payload.copy()

    # 更新过期时间为30分钟
    payload_copy["exp"] = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload_copy["iat"] = datetime.now(timezone.utc)

    token: str = jwt.encode(payload_copy, key=SECRET_KEY, algorithm=ALGORITHM)
    return token


# 解码JWT ，从令牌中提取用户信息
# 每次请求到达后端时，从请求头中提取令牌，然后调用此函数验证令牌的有效性
# 返回 当时用户的信息
def verify_jwt(token: str) -> dict:
    try:
        payload: dict[str, Any] = jwt.decode(token, key=SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")