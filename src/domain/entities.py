from dataclasses import dataclass, field
from datetime import datetime
from abc import ABC, abstractmethod
from typing import TypeVar
import re
from .responses import ValidateResponse


@dataclass
class BaseEntity(ABC):
    id: int | str

    @abstractmethod
    def is_valid(self) -> ValidateResponse:
        pass


EntityType = TypeVar("EntityType", bound=BaseEntity)


@dataclass
class UserEntity(BaseEntity):
    username: str
    email: str

    created_at: datetime = field(default_factory=datetime.now)

    def is_valid(self) -> ValidateResponse:
        if len(self.username) <= 3 or len(self.username) >= 25:
            return ValidateResponse(
                is_valid=False, message="The username length should be from 4 to 24."
            )

        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not bool(re.match(pattern, self.email)):
            return ValidateResponse(is_valid=False, message="Invalid email format.")

        return ValidateResponse(is_valid=True)
