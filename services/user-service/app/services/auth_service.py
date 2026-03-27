from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.user_model import User
from shared.exception import AppException
from app.repositories.user_repo import UserRepository
from fastapi import status
from app.core.security import hash_password, verify_password, create_access_token


class AuthService:
    def __init__(self, session: AsyncSession):
        self.user_repo = UserRepository(session)

    # ------------------- Register User ------------------- #
    async def register_user(self, username: str, email: str, password: str) -> User:
        # Check if user with the same email already exists
        existing_user = await self.user_repo.get_user_by_email(email)
        if existing_user:
            raise AppException(
                message="User already exists",
                status_code=status.HTTP_409_CONFLICT,
            )

        # Create new user
        new_user = User(
            username=username, email=email, password=hash_password(password)
        )
        return await self.user_repo.create_user(new_user)

    # ------------------- Login User ------------------- #
    async def login_user(self, email: str, password: str) -> str:
        user = await self.user_repo.get_user_by_email(email)
        if not user or not verify_password(password, user.password):
            raise AppException(
                message="Invalid email or password",
                status_code=status.HTTP_401_UNAUTHORIZED,
            )

        token = create_access_token(data={"user_id": str(user.id)})

        return token
