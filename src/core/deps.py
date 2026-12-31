from agent.src.core.exceptions import BizException
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from agent.src.infra.database import get_db

from agent.src.utils.jwt_utils import verify_jwt, oauth2_scheme
from agent.src.modules.user.model import User

# oauth2_scheme 是一个依赖项，用于获取当前请求的JWT令牌 是fastapi自带的
# 以后前端发送的请求是
# GET xxxx
# Authorization: Bearer <token>

# 根据 token 的用户id ，查询用户的完整信息

async def get_current_user(
    db: AsyncSession = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> User:
    # 从 JWT 令牌中提取用户 
    try:
        payload = verify_jwt(token)
        user_id = int(payload.get("sub"))
    except BizException :
        raise BizException(message="未登录或token过期")
    user = await db.get(User, user_id)
    if not user:
        raise BizException(message="用户不存在")
    if user.is_active:
        raise BizException(message="用户已被禁用")
    return user
   