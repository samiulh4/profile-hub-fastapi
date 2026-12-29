from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from sqlalchemy.exc import (
    IntegrityError,
    OperationalError,
    DataError,
    ProgrammingError,
    SQLAlchemyError,
)

from app.core.logger import logger


def error_response(e: Exception, data: dict | None = None) -> JSONResponse:

    if isinstance(e, RequestValidationError):
        code = status.HTTP_422_UNPROCESSABLE_ENTITY
        message = "Request validation failed."
        logger.warning("Request validation error: %s", e)

    elif isinstance(e, HTTPException):
        code = e.status_code
        message = str(e.detail)
        logger.warning("HTTP error %s: %s", e.status_code, e.detail)

    elif isinstance(e, ValueError):
        code = status.HTTP_400_BAD_REQUEST
        message = str(e)
        logger.warning("Value error: %s", e)

    elif isinstance(e, TypeError):
        code = status.HTTP_400_BAD_REQUEST
        message = "Invalid data type."
        logger.warning("Type error: %s", e)

    elif isinstance(e, KeyError):
        code = status.HTTP_400_BAD_REQUEST
        message = "Required data is missing."
        logger.warning("Missing key: %s", e)

    elif isinstance(e, IntegrityError):
        code = status.HTTP_409_CONFLICT
        message = "A data integrity conflict occurred."
        logger.error("Database integrity error", exc_info=e)

    elif isinstance(e, OperationalError):
        code = status.HTTP_503_SERVICE_UNAVAILABLE
        message = "Database service is temporarily unavailable."
        logger.error("Database operational error", exc_info=e)

    elif isinstance(e, DataError):
        code = status.HTTP_400_BAD_REQUEST
        message = "Invalid data provided."
        logger.error("Database data error", exc_info=e)

    elif isinstance(e, ProgrammingError):
        code = status.HTTP_500_INTERNAL_SERVER_ERROR
        message = "A database operation could not be completed."
        logger.error("Database programming error", exc_info=e)

    elif isinstance(e, SQLAlchemyError):
        code = status.HTTP_500_INTERNAL_SERVER_ERROR
        message = "A database error occurred. Please try again later."
        logger.error("Database error", exc_info=e)

    else:
        code = status.HTTP_500_INTERNAL_SERVER_ERROR
        message = "An unexpected error occurred. Please try again later."
        logger.error("Unexpected application error", exc_info=e)

    return JSONResponse(
        status_code=code,
        content={
            "success": False,
            "message": message,
            "data": data if data is not None else {},
        },
    )
