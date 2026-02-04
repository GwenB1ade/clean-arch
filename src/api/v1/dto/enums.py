from enum import Enum


class UserRole(str, Enum):
    """Перечисление ролей пользователя"""

    USER = "User"
    ADMIN = "Admin"
    MODERATOR = "Moderator"
