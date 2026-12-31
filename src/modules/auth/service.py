

from datetime import datetime
import redis.asyncio as redis
from agent.src.core.exceptions import BizException
from agent.src.modules.user.repository import UserRepository
from agent.src.modules.captcha.service import CaptchaService
from sqlalchemy.ext.asyncio.session import AsyncSession
from agent.src.modules.auth.schema import LoginRequest,TokenResponse

from agent.src.modules.captcha.schema import CaptchaVerifyRequest

from agent.src.utils.password_utils import verify_password

from agent.src.utils.jwt_utils import encode_jwt


class AuthService:
    def __init__(self, db: AsyncSession, redis: redis.Redis) -> None:
        self.db = db
        self.captcha_svc = CaptchaService(redis)
        self.user_repo = UserRepository(db)


    async def login(self,data: LoginRequest) -> TokenResponse:

        # 1.校验验证码
        captcha_verify_req = CaptchaVerifyRequest(
            key=data.captcha_key,
            code=data.captcha_code,
        )
        await self.captcha_svc.verify_captcha(captcha_verify_req)
        # 2.到这里说明校验成功，  查询用户信息
        user= await self.user_repo.get_by_username(data.username)
        if not user:
            raise BizException(message="用户不存在")
        if not user.is_active:
            raise BizException(message="用户已被禁用")

        
        # 3.校验密码
        if not verify_password(data.password,user.hashed_password):
            raise BizException(message="密码错误")

        # 4.生成token sub为字符串类型
        payload= {
            "sub": str(user.id),
            "username": user.username,
            "email": user.email,
        }
        token= encode_jwt(payload)
        # 5.更新最后一次登入时间
        user.last_login = datetime.now()
        await self.user_repo.update(user)


        return TokenResponse(access_token=token)
        
        