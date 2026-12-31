from fastapi import FastAPI

from agent.src.core.config import get_settings
from agent.src.middlewares.logging import LoggingMiddleware
from agent.src.core.exceptions import register_exception_handlers
from agent.src.core.logger import setup_logger, logger
from agent.src.infra.database import engine
from agent.src.modules.user.api import router as user_router
from contextlib import asynccontextmanager
from agent.src.modules.captcha.api import router as captcha_router
from agent.src.modules.auth.api import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logger()#配置日志组件
    settings = get_settings()
    logger.info(f"{settings.APP_NAME} 启动 | 环境: {settings.APP.ENV}")
    # 应用启动时执行
    yield
    # 应用关闭时执行
    # 关闭数据库连接
    await engine.dispose()
    
    logger.info(f"{settings.APP_NAME} 关闭")

              



def create_app() -> FastAPI:
    
    settings = get_settings()
    app = FastAPI(
        title=settings.APP_NAME,
        version="1.0.0",
        debug=settings.APP_DEBUG,
    )

    # 注册日志中间件
    app.add_middleware(LoggingMiddleware)

    # 注册异常处理函数
    register_exception_handlers(app)

    app.include_router(user_router, prefix="/api/v1")

    # 注册验证码路由
    app.include_router(captcha_router, prefix="/api/v1")

    app.include_router(auth_router, prefix="/api/v1")

    
    return app

app = create_app()
@app.get("/health")
async def root():
    return {"status": "ok"}
