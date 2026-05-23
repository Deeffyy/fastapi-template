import asyncio
import logging
from app.db.base import engine, Base, AsyncSessionLocal
from app.models import user  # noqa: F401 — ensure models are imported
from app.core.security import hash_password
from app.models.user import User
from sqlalchemy import select

logger = logging.getLogger(__name__)


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables created")


async def create_superuser():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.is_superuser == True))
        admin = result.scalar_one_or_none()
        if not admin:
            admin = User(
                email="admin@example.com",
                username="admin",
                hashed_password=hash_password("changeme"),
                full_name="Administrator",
                is_superuser=True,
                is_active=True,
            )
            db.add(admin)
            await db.commit()
            logger.info("Superuser created: admin@example.com / changeme")
        else:
            logger.info("Superuser already exists")


async def init():
    await create_tables()
    await create_superuser()


if __name__ == "__main__":
    asyncio.run(init())
