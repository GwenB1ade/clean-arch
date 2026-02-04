from datetime import datetime
from fastapi import APIRouter
from src.api.v1.dto import requests, responses
from src.api.v1 import dto

router = APIRouter(prefix="/users")


@router.post(
    "/",
    status_code=201,
    summary="Создание пользователя",
    description="""
    Создает нового пользователя!

    Требования:
    * Уникальный Email и Name
    """,
    responses={
        201: {"description": "Пользователь создан"},
        400: {"description": "Неверные данные"},
    },
)
async def create_user(data: requests.UserRequest) -> responses.MessageResponse:
    # Бизнес логика!!!
    return responses.MessageResponse(
        message="Пользователь успешно создан", successfully=True
    )


@router.get(
    "/{id}",
    summary="Получение пользователя по ID",
    description="""
    Получение пользователя по ID. Если такого нету, возвращает None
    """,
    responses={
        200: {"description": "Пользователь найден"},
        404: {"description": "Такого пользователя нету, либо неверный ID"},
    },
)
async def get_user(
    id: int,
) -> responses.UserResponse:
    # Бизнес логика!!!
    return responses.UserResponse(
        id=id,
        name="John",
        email="johnemail@gmail.com",
        date_of_reg=datetime.now(),
        first_name="John",
        last_name="Doe",
        date_of_birth=datetime.strptime("01.01.1999", "%d.%m.%Y"),
        age=34,
        role=dto.UserRole.USER,
    )
