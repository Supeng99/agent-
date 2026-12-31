from typing import LiteralString
import uuid

from redis.asyncio.client import Redis
from agent.src.core.exceptions import BizException
from agent.src.modules.captcha.schema import CaptchaRead,CaptchaVerifyRequest
import random
import string
from captcha.image import ImageCaptcha
import base64
from io import BytesIO


class CaptchaService:

    # 验证码的过期时间
    CAPTCHA_EXPIRE: int = 60*5
    # 验证码的key前缀
    CAPTCHA_KEY_PREFIX: str = "captcha:"
    def __init__(self, redis: Redis) -> None:
        self.redis = redis

    def random_code(self) -> str:
        # 生成随机验证码
        code: LiteralString = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
        # 去除可能混淆的字符
        code: LiteralString = code.replace("O", "0").replace("I", "1").replace("l", "1").replace("5", "S")
        
        return code
        
        



    # 创建验证码
    async def create_captcha(self) -> CaptchaRead:
        # 生成验证码
        code: str = self.random_code()

        # 验证码的唯一id
        captcha_id = str(uuid.uuid4())

        # 生成验证码
        key: str = f"{self.CAPTCHA_KEY_PREFIX}{captcha_id}"

        # 存储验证码到redis
        await self.redis.set(key, code, ex=self.CAPTCHA_EXPIRE)

        # =========以上 服务端 保存验证码到redis =========
        # ========= 生成验证码图片，并编码为base64字符串 =========
        # 生成验证码图片
        image_captcha = ImageCaptcha(width=324, height=108)

        image_data: BytesIO = image_captcha.generate(code)
        b64: str = base64.b64encode(image_data.read()).decode()
        
        return CaptchaRead(
            key=captcha_id,
            image=f"data:image/png;base64,{b64}"
        )
      

    # 验证验证码
    async def verify_captcha(self, captcha: CaptchaVerifyRequest) -> bool:
        # 从redis中获取验证码
        code: str = await self.redis.get(f"{self.CAPTCHA_KEY_PREFIX}{captcha.key}")
        if code is None:
            raise BizException(message="验证码不存在或已过期")
        if code.lower() != captcha.code.lower():
            raise BizException(message="验证码错误")

        # 删除验证码
        await self.redis.delete(f"{self.CAPTCHA_KEY_PREFIX}{captcha.key}")
        return True
