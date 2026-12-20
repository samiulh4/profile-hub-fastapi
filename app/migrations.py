from app.core.database import Base, engine

from app.modules.user import models as user_models


async def run_migrations():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
