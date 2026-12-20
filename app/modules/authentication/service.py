from datetime import datetime, timezone

from fastapi.concurrency import run_in_threadpool
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.modules.authentication.schemas import SignUpRequest
from app.modules.user.models import User

DEFAULT_USER_TYPE = "GENERAL"
DEFAULT_USER_STATUS = False
ALREADY_REGISTERED = "User with this identity already registered."


async def sign_up(db: AsyncSession, payload: SignUpRequest) -> User:
    result = await db.execute(
        select(User.id).where(User.user_identity == payload.user_identity)
    )
    if result.scalar_one_or_none() is not None:
        raise ValueError(ALREADY_REGISTERED)

    now = datetime.now(timezone.utc)
    user = User(
        user_identity=payload.user_identity,
        user_full_name=payload.user_full_name,
        user_email=payload.user_email,
        user_mobile=payload.user_mobile,
        user_gender=payload.user_gender,
        user_birthday=payload.user_birthday,
        user_status=DEFAULT_USER_STATUS,
        # Hashing is CPU-bound; keep it off the event loop.
        user_password=await run_in_threadpool(hash_password, payload.user_password),
        user_type=DEFAULT_USER_TYPE,
        created_at=now,
        updated_at=now,
    )
    db.add(user)
    try:
        await db.commit()
    except IntegrityError:
        # Lost a race with a concurrent sign-up for the same identity.
        await db.rollback()
        raise ValueError(ALREADY_REGISTERED)

    return user
