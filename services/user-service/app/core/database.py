from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.config import env

connection_string: str = str(env.DATABASE_URL).replace(
    "postgresql", "postgresql+psycopg"
)
engine = create_async_engine(
    connection_string,
    connect_args={"sslmode": "require"},
    echo=False,
    pool_pre_ping=True,
)


async def get_session():
    async with AsyncSession(engine) as session:
        yield session


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
