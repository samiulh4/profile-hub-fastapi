from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.user.models import User


async def get_user_by_identity(identity: str, db: AsyncSession) -> User | None:
    result = await db.execute(select(User).where(User.user_identity == identity))
    return result.scalar_one_or_none()