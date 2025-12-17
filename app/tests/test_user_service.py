import pytest

from app.core.security import verify_password
from app.schemas.user import UserCreate
from app.services import user_service


@pytest.mark.asyncio
async def test_create_user_hashes_password(session):
    payload = UserCreate(
        username="pietro",
        email="pietro@example.com",
        password="password",
    )

    user = await user_service.create_user(payload, session)

    assert user.id is not None
    assert user.email == "pietro@example.com"
    assert user.hashed_password != "password"
    assert verify_password("password", user.hashed_password) is True

@pytest.mark.asyncio
async def test_authenticate_user_ok(session):
    payload = UserCreate(
        username="test",
        email="test@example.com",
        password="secret123",
    )
    await user_service.create_user(payload, session)

    user = await user_service.authenticate_user(
        email="test@example.com",
        password="secret123",
        session=session,
    )

    assert user is not None
    assert user.email == "test@example.com"

@pytest.mark.asyncio
async def test_authenticate_user_wrong_password_returns_none(session):
    payload = UserCreate(
        username="test2",
        email="test2@example.com",
        password="secret123",
    )
    await user_service.create_user(payload, session)

    user = await user_service.authenticate_user(
        email="test2@example.com",
        password="wrong",
        session=session,
    )

    assert user is None

@pytest.mark.asyncio
async def test_authenticate_user_unknown_email_returns_none(session):
    user = await user_service.authenticate_user(
        email="missing@example.com",
        password="whatever",
        session=session,
    )
    assert user is None