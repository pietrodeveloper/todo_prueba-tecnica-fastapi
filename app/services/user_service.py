
from typing import Optional

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.security import hash_password, verify_password
from app.database.models import User
from app.schemas.user import UserCreate


async def create_user(
    user_create: UserCreate,
    session: AsyncSession,
) -> User:
    hashed_password = hash_password(user_create.password)

    user = User(
        **user_create.model_dump(exclude={"password"}),
        hashed_password=hashed_password,
    )

    session.add(user)
    await session.commit()
    await session.refresh(user)

    return user

async def authenticate_user(
    email: str,
    password: str,
    session: AsyncSession, 
) -> Optional[User]:
    result = await session.exec(
        select(User).where(User.email == email)
    )

    user = result.first()

    if user is None:
        return None
    
    if not verify_password(password, user.hashed_password):
        return None
    
    return user
