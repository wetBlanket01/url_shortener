import secrets
import string

from app.config import settings


def generate_short_code() -> str:
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(settings.SHORT_CODE_LENGTH))
