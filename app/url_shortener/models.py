from sqlalchemy.orm import mapped_column, Mapped

from app.dao.database import Base, str_uniq


class Url(Base):
    original_url: Mapped[str]
    short_code: Mapped[str_uniq]
    clicks: Mapped[int] = mapped_column(default=0, server_default="0")
