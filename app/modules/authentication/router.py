import logging

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.authentication import service
from app.modules.authentication.schemas import SignUpRequest

from app.core.response import error_response

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])


def _error_response(db: Session, e: Exception) -> JSONResponse:
    """One place to turn any exception into the standard error response."""
    if isinstance(e, ValueError):
        code, message = status.HTTP_409_CONFLICT, str(e)
    else:
        db.rollback()
        logger.exception("Request failed")
        if isinstance(e, IntegrityError):
            code, message = (
                status.HTTP_409_CONFLICT,
                "User already exists or required data is missing.",
            )
        elif isinstance(e, SQLAlchemyError):
            code, message = (
                status.HTTP_500_INTERNAL_SERVER_ERROR,
                "A database error occurred. Please try again later.",
            )
        else:
            code, message = (
                status.HTTP_500_INTERNAL_SERVER_ERROR,
                "An unexpected error occurred. Please try again later.",
            )
    return JSONResponse(
        status_code=code,
        content={"success": False, "message": message, "data": {}},
    )


@router.post("/sign-up")
async def sign_up(signup_request: SignUpRequest, db: AsyncSession = Depends(get_db)):
    try:
        await service.sign_up(db, signup_request)
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "success": True,
                "message": "User registered successfully.",
                "data": {},
            },
        )
    except Exception as e:
        return error_response(e)
