from fastapi import Depends, HTTPException, Request
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import decode_jwt_token
from app.modules.user.models import User
from app.modules.user.service import get_user_by_identity


async def get_current_user(
    request: Request, db: AsyncSession = Depends(get_db)
) -> User:

    token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(status_code=401, detail="Authentication required")

    try:
        payload = decode_jwt_token(token)

        user_identity = payload["sub"]

    except (JWTError, ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = await get_user_by_identity(db, user_identity)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user
