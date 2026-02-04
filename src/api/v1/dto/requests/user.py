from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict
from typing import Optional

from src.api.v1.dto.enums import UserRole


class UserRequest(BaseModel):
    """Модель для создания нового пользователя"""

    name: str = Field(
        ..., min_length=3, max_length=50, description="Имя пользователя (логин)"
    )
    email: EmailStr = Field(..., description="Email пользователя")
    password: str = Field(..., min_length=8, description="Пароль пользователя")
    first_name: Optional[str] = Field(None, max_length=100, description="Имя")
    last_name: Optional[str] = Field(None, max_length=100, description="Фамилия")
    date_of_birth: Optional[datetime] = Field(None, description="Дата рождения")
    role: UserRole = Field(default=UserRole.USER, description="Роль пользователя")

    # Валидаторы
    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Дополнительная валидация имени пользователя"""
        if v.strip() != v:
            raise ValueError(
                "Имя пользователя не должно содержать пробелы в начале или конце"
            )
        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "john_doe",
                "email": "john@example.com",
                "password": "password123",
                "first_name": "John",
                "last_name": "Doe",
                "date_of_birth": "1990-01-01",
                "role": "User",
            }
        }
    )
