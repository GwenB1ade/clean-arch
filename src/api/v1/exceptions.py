from datetime import datetime
from typing import Any, Dict, Optional

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import HTTPException

from .logger import logger


async def exception_500(request: Request, exc):
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


async def http_exception_handler(request: Request, exc):
    """
    Обработчик всех HTTPException
    """
    logger.error(
        f"{exc.__repr__()}",
        extra={
            "path": request.url.path,
            "method": request.method,
            "headers": dict(request.headers),
            "status_code": exc.status_code,
            "detail": exc.detail,
            "client": request.client.host if request.client else None,
        },
    )

    error_response = {
        "error": {"code": exc.status_code, "message": exc.detail, "type": "http_error"},
        "path": request.url.path,
        "timestamp": datetime.now().isoformat(),
    }

    # Добавляем дополнительные заголовки
    headers = exc.headers or {}

    return JSONResponse(
        status_code=exc.status_code, content=error_response, headers=headers
    )


class BaseAPIException(HTTPException):
    """Базовое исключение для API"""

    def __init__(
        self,
        status_code: int,
        detail: Any = None,
        headers: Optional[Dict[str, str]] = None,
        error_code: Optional[str] = None,
        **extra: Any,
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)
        self.error_code = error_code or f"ERR_{status_code}"
        self.extra = extra


class NotFoundException(BaseAPIException):
    """Ресурс не найден"""

    def __init__(self, detail: Optional[str] = None):
        super().__init__(
            status_code=404,
            detail=detail,
            error_code="NOT_FOUND",
        )


class ValidationException(BaseAPIException):
    """Ошибка бизнес-валидации (не путать с Pydantic)"""

    def __init__(self, field: str, message: str, value: Any = None):
        super().__init__(
            status_code=400,
            detail=message,
            error_code="VALIDATION_ERROR",
            field=field,
            value=value,
        )


class AuthenticationException(BaseAPIException):
    """Ошибка аутентификации"""

    def __init__(self, message: str = "Authentication failed"):
        super().__init__(
            status_code=401,
            detail=message,
            error_code="AUTH_ERROR",
            headers={"WWW-Authenticate": "Bearer"},
        )


class AuthorizationException(BaseAPIException):
    """Ошибка авторизации"""

    def __init__(self, resource: str, action: str, message: Optional[str] = None):
        if message is None:
            message = f"Not authorized to {action} {resource}"

        super().__init__(
            status_code=403,
            detail=message,
            error_code="FORBIDDEN",
            resource=resource,
            action=action,
        )


class RateLimitException(BaseAPIException):
    """Превышен лимит запросов"""

    def __init__(
        self,
        limit: int,
        window: int,  # секунды
        retry_after: int,  # секунды
    ):
        super().__init__(
            status_code=429,
            detail=f"Rate limit exceeded: {limit} requests per {window} seconds",
            error_code="RATE_LIMIT",
            limit=limit,
            window=window,
            retry_after=retry_after,
            headers={"Retry-After": str(retry_after)},
        )
