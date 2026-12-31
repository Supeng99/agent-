from sqlalchemy.ext.asyncio import AsyncSession
from agent.src.modules.user.model import User
from agent.src.modules.user.repository import UserRepository
from agent.src.modules.user.schema import UserCreate
from agent.src.core.exceptions import BizException
from agent.src.utils.password_utils import hash_password


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)


    async def create_user(self, data: UserCreate) -> User:
        existing_user = await self.repo.get_by_username(data.username)
        if existing_user:
            raise BizException(message="用户名已存在")
        existing_user = await self.repo.get_by_email(data.email)
        if existing_user:
            raise BizException(message="邮箱已存在")
        
        user = User(
            username=data.username,
            email=data.email,
            hashed_password=hash_password(data.password),
        )
        return await self.repo.create(user)
    
    async def get_user(self,user_id: int) -> User:
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise BizException(message="用户不存在")
        return user
    
    async def list_users(self,offset: int =0, limit: int =100):
        return await self.repo.get_all(offset=offset, limit=limit)  
    
    