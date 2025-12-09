from dataclasses import dataclass
from abc import ABC
from typing import Generic, Optional
from .enums_ import StatusEnum
from .entities import EntityType


@dataclass
class BaseResponse(ABC, Generic[EntityType]):
    status: StatusEnum
    data: EntityType | list[EntityType] | None
    message: Optional[str]


@dataclass
class ValidateResponse:
    is_valid: bool
    message: Optional[str] = "Validation was completed successfully"


@dataclass
class ResultResponse:
    completed_successfully: bool
    message: Optional[str] = "Task completed successfully"
