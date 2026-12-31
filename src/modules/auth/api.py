from fastapi import APIRouter,Depends
import redis.asyncio as redis
from agent.src.infra.database import get_db
from agent.src.infra.redis_cache import get_redis_client
from agent.src.modules.auth.service import AuthService
from sqlalchemy.ext.asyncio import AsyncSession
from agent.src.modules.auth.schema import LoginRequest, TokenResponse
from agent.src.core.base_schema import ResponseSchema




router = APIRouter(prefix="/auth",tags=["认证"])

# 依赖注入 AuthService

def get_auth_service(
    db: AsyncSession = Depends(get_db),
    redis_client: redis.Redis = Depends(get_redis_client),
) -> AuthService:
    return AuthService(db, redis_client)


# POST /api/v1/auth/login
@router.post("/login",response_model=ResponseSchema[TokenResponse],summary="用户登入")
async def login(data: LoginRequest,svc: AuthService = Depends(get_auth_service)) -> ResponseSchema[TokenResponse]:


    resp = await svc.login(data)

    return ResponseSchema[TokenResponse](data=resp)
