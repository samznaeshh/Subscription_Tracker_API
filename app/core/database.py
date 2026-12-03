# app/core/database.py
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings

engine = create_async_engine(
    str(settings.database_url),
    pool_pre_ping=True, # проверять соединение перед использованием
)

async_session_factory = async_sessionmaker(engine, expire_on_commit=False)