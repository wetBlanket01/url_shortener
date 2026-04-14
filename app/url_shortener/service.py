from fastapi import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from app.url_shortener.models import Url
from app.url_shortener.schemas import OriginalUrl, ShortCode, UrlWithShortCode
from app.url_shortener.dao import UrlDao
from app.url_shortener.utils import generate_short_code


class URLShortenerService:
    def __init__(self, session: AsyncSession):
        self.dao = UrlDao(session)

    async def get_or_create_short_code(self, url: str) -> Url:
        existing = await self.dao.find_one_or_none(filters=OriginalUrl(original_url=url))
        if existing:
            return existing
        for _ in range(5):
            short_code = generate_short_code()
            existing_code = self.dao.find_one_or_none(filters=ShortCode(short_code=short_code))
            if not existing_code:
                return await self.add_short_code(url=url, short_code=short_code)
        raise HTTPException(status_code=500, detail="Failed to generate unique short code")

    async def get_url_by_short_code(self, short_code: str) -> Url | None:
        return await self.dao.find_one_or_none(filters=ShortCode(short_code=short_code))

    async def add_short_code(self, url: str, short_code: str) -> Url:
        return await self.dao.add(values=UrlWithShortCode(original_url=url, short_code=short_code))

    async def increment_clicks(self, short_code: str):
        return await self.dao.update(values={'clicks': Url.clicks + 1}, filters=ShortCode(short_code=short_code))
