from fastapi import APIRouter, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession

from app.database.session import get_session
from app.schemas.user import UserCreate, UserRead
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])

# ------------------------------------------
# POST /api/users -> create new user
# ------------------------------------------
@router.post(
    "/",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
async def register_user(
    user_create: UserCreate,
    session: AsyncSession = Depends(get_session)
):
    user = await user_service.create_user(user_create, session)
    return user
