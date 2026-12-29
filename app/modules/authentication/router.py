import logging

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_password, create_jwt_token
from app.modules.authentication import service
from app.modules.authentication.schemas import SignUpRequest, SignInRequest
from app.modules.user import service as user_service
from app.modules.user.models import User
from app.modules.authentication.dependencies.authentication import get_current_user

from app.core.response import error_response

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])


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


@router.post("/sign-in")
async def sign_in(payload: SignInRequest, db: AsyncSession = Depends(get_db)):
    try:
        user = await user_service.get_user_by_identity(db, payload.user_identity)

        if not user or not verify_password(payload.user_password, user.user_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid identity or password",
            )

        access_token = create_jwt_token(user.user_identity)

        response = JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "success": True,
                "message": "User sign in successfully.",
                "data": {
                    "user_identity": user.user_identity,
                    "user_email": user.user_email,
                    "user_mobile": user.user_mobile,
                    "user_full_name": user.user_full_name,
                    "user_gender": user.user_gender.value,
                },
            },
        )
        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=900,
            path="/",
        )
        return response
    except Exception as e:
        return error_response(e)


@router.get("/profile")
async def profile(user: User = Depends(get_current_user)):
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "success": True,
            "message": "User profile fetched successfully.",
            "data": {
                "user_identity": user.user_identity,
                "user_email": user.user_email,
                "user_mobile": user.user_mobile,
                "user_full_name": user.user_full_name,
                "user_gender": user.user_gender.value,
            },
        },
    )


@router.post("/sign-out")
async def sign_out():
    response = JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "success": True,
            "message": "User signed out successfully.",
            "data": {},
        },
    )
    response.delete_cookie(
        key="access_token",
        path="/",
        httponly=True,
        secure=False,
        samesite="lax",
    )
    return response
