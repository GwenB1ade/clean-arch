from datetime import datetime
from pydantic import EmailStr
from .base import BaseDTO


class UserDTO(BaseDTO):
    username: str
    email: EmailStr
    created_at: datetime
