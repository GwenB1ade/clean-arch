from abc import ABC, abstractmethod
from typing import Generic, Optional
from .responses import ResultResponse
from .entities import EntityType


class BaseICRUDRepository(ABC, Generic[EntityType]):
    @abstractmethod
    async def get_one(self, id: int | str) -> Optional[EntityType]:
        pass

    @abstractmethod
    async def get_one_by(self, **kwargs) -> Optional[EntityType]:
        pass

    @abstractmethod
    async def get_many_by(self, **kwargs) -> Optional[list[EntityType]]:
        pass

    @abstractmethod
    async def create(self, entity: EntityType) -> ResultResponse:
        pass

    @abstractmethod
    async def delete(self, id: int | str) -> ResultResponse:
        pass

    @abstractmethod
    async def update(self, id: int | str, entity: EntityType) -> ResultResponse:
        pass
