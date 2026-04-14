from typing import Annotated

from fastapi import APIRouter, status, Depends, HTTPException, Path
from fastapi.responses import RedirectResponse

from app.url_shortener.schemas import OriginalUrl, UrlInfo
from app.url_shortener.service import URLShortenerService
from app.dependencies.url_service_dep import get_url_read_service, get_url_write_service

router = APIRouter()


@router.post(path='/shorten/', status_code=status.HTTP_201_CREATED, response_model=UrlInfo)
async def shorten_url(
        original_url: OriginalUrl,
        service: Annotated[URLShortenerService, Depends(get_url_write_service)]
):
    return await service.get_or_create_short_code(url=str(original_url.original_url))


@router.get(path='/{short_code}', status_code=status.HTTP_307_TEMPORARY_REDIRECT)
async def redirect_by_short_code(
        short_code: Annotated[
            str,
            Path(
                min_length=6,
                max_length=6,
                pattern=r'^[a-zA-Z0-9]+$',
                description='6-character alphanumeric short code'
            )
        ],
        service: Annotated[URLShortenerService, Depends(get_url_write_service)]
):
    record = await service.get_url_by_short_code(short_code=short_code)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Short code not found'
        )
    await service.increment_clicks(short_code=short_code)
    return RedirectResponse(url=record.original_url)


@router.get(path='/{short_code}/stats', response_model=UrlInfo)
async def get_url_stats(
        short_code: Annotated[
            str,
            Path(
                min_length=6,
                max_length=6,
                pattern=r'^[a-zA-Z0-9]+$',
                description='6-character alphanumeric short code'
            )
        ],
        service: Annotated[URLShortenerService, Depends(get_url_read_service)]
):
    record = await service.get_url_by_short_code(short_code=short_code)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Short code not found'
        )
    return record
