from typing import Annotated
from datetime import datetime

from pydantic import BaseModel, HttpUrl, field_validator, Field, ConfigDict, AfterValidator

from app.config import settings


UrlStr = Annotated[HttpUrl, AfterValidator(str)]


class OriginalUrl(BaseModel):
    original_url: UrlStr = Field(description="Original URL")
    model_config = ConfigDict(from_attributes=True)


class ShortCode(BaseModel):
    short_code: str = Field(description="Short code for redirecting by original URL")

    @field_validator('short_code')
    @classmethod
    def validate_short_code(cls, short_code: str):
        if not short_code.isalnum():
            raise ValueError('Short code must contain only letters and numbers')
        if len(short_code) != settings.SHORT_CODE_LENGTH:
            raise ValueError('Short code must be a 6 digit length string and contain only letters and numbers')
        return short_code


class UrlInfo(OriginalUrl, ShortCode):
    id: int
    created_at: datetime
    clicks: int


class UrlWithShortCode(OriginalUrl, ShortCode):
    pass


class Clicks(BaseModel):
    clicks: int = Field(description="Count of clicks on redirect code")
