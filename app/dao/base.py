from typing import TypeVar, Type

from loguru import logger
from pydantic import BaseModel
from sqlalchemy import select, update as sqlalchemy_update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.dao.database import Base

T = TypeVar("T", bound=Base)


class BaseDAO:
    model: Type[T] = None

    def __init__(self, session: AsyncSession):
        self._session = session
        if self.model is None:
            raise ValueError('The model must be specified in the child class')

    async def find_one_or_none(self, filters: BaseModel):
        filter_dict = filters.model_dump(exclude_unset=True)
        try:
            query = select(self.model).filter_by(**filter_dict)
            result = await self._session.execute(query)
            record = result.scalar_one_or_none()
            return record
        except SQLAlchemyError as e:
            logger.error(f'Error while find record by filters {filter_dict}: {e}')
            raise

    async def add(self, values: BaseModel):
        values_dict = values.model_dump(exclude_unset=True)
        try:
            new_instance = self.model(**values_dict)
            self._session.add(new_instance)
            await self._session.flush()
            return new_instance
        except SQLAlchemyError as e:
            logger.error(f'Error while add values {values_dict}: {e}')
            raise

    async def update(self, values: dict, filters: BaseModel):
        filter_dict = filters.model_dump(exclude_unset=True)
        try:
            query = (
                sqlalchemy_update(self.model)
                .filter_by(**filter_dict)
                .values(**values)
            )
            result = await self._session.execute(query)
            await self._session.flush()
            return result
        except SQLAlchemyError as e:
            logger.error(f'Error while update values: {e}')
