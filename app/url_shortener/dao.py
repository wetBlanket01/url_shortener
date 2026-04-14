from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from loguru import logger

from app.url_shortener.models import Url
from app.dao.base import BaseDAO


class UrlDao(BaseDAO):
    model = Url
