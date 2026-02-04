from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict
from typing import Optional

from src.api.v1.dto.enums import UserRole


class UserResponse(BaseModel):
    """Модель для ответа с данными пользователя (без пароля)"""

    id: int
    name: str
    email: EmailStr
    date_of_reg: datetime
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    age: Optional[int] = Field(None, description="Возраст в годах", ge=0)
    role: UserRole

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "john_doe",
                "email": "john@example.com",
                "date_of_reg": "2024-01-01T12:00:00",
                "first_name": "John",
                "last_name": "Doe",
                "date_of_birth": "1990-01-01",
                "age": 34,
                "role": "User",
            }
        },
    )

    @field_validator("age")
    @classmethod
    def calculate_age(cls, v: Optional[int], info) -> Optional[int]:
        """Вычисляем возраст на основе даты рождения"""
        # Получаем значение date_of_birth из данных модели
        if "date_of_birth" in info.data and info.data["date_of_birth"]:
            birth_date = info.data["date_of_birth"]
            today = date.today()
            age = (
                today.year
                - birth_date.year
                - ((today.month, today.day) < (birth_date.month, birth_date.day))
            )
            return age
        return None
