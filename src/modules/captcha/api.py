from fastapi import APIRouter,Depends
from agent.src.infra.redis_cache import get_redis_client
import redis.asyncio as redis
from agent.src.modules.captcha.schema import CaptchaRead,CaptchaVerifyRequest
from agent.src.modules.captcha.service import CaptchaService
from agent.src.core.base_schema import ResponseSchema




router = APIRouter(prefix="/captcha",tags=["验证码"])

# 注入CaptchaService依赖 ，CaptchaService依赖redis
def get_captcha_service(redis: redis.Redis = Depends(get_redis_client)) -> CaptchaService:
    return CaptchaService(redis=redis)

# GET /api/v1/captcha 获取验证码
@router.get("",response_model=ResponseSchema[CaptchaRead],summary="获取验证码")
async def get_captcha(
    svc: CaptchaService = Depends(get_captcha_service),
) -> ResponseSchema[CaptchaRead]:
    captcha: CaptchaRead = await svc.create_captcha()
    return ResponseSchema[CaptchaRead](data=captcha)
    

@router.post("",response_model=ResponseSchema[bool],summary="验证验证码")
async def verify_captcha(
    captcha: CaptchaVerifyRequest,
    svc: CaptchaService = Depends(get_captcha_service),
    
) -> ResponseSchema[bool]:
    
    return ResponseSchema[bool](data=await svc.verify_captcha(captcha))


# POST /api/v1/captcha/verify
# Content-Type: application/json

# {
#     "key": "550e8400-e29b-41d4-a716-446655440000",
#     "code": "A3BX"
# }