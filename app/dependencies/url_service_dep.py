from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.url_shortener.service import URLShortenerService
from app.dependencies.dao_dep import get_session_with_commit, get_session_without_commit


def get_url_read_service(
        session: Annotated[AsyncSession, Depends(get_session_without_commit)]
) -> URLShortenerService:
    return URLShortenerService(session)


def get_url_write_service(
        session: Annotated[AsyncSession, Depends(get_session_with_commit)]
) -> URLShortenerService:
    return URLShortenerService(session)
