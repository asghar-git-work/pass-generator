"""Password generation logic."""
import secrets
import string

from config import Config


LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?"


def _build_pool() -> str:
    pool = LOWER
    if Config.USE_UPPER:
        pool += UPPER
    if Config.USE_DIGITS:
        pool += DIGITS
    if Config.USE_SYMBOLS:
        pool += SYMBOLS
    return pool


def _required_chars() -> list[str]:
    """Ensure at least one char from each enabled class."""
    req = [secrets.choice(LOWER)]
    if Config.USE_UPPER:
        req.append(secrets.choice(UPPER))
    if Config.USE_DIGITS:
        req.append(secrets.choice(DIGITS))
    if Config.USE_SYMBOLS:
        req.append(secrets.choice(SYMBOLS))
    return req


def generate_password(length: int | None = None) -> str:
    """Generate a secure password of the given length."""
    if length is None:
        length = Config.PASSWORD_LENGTH
    if length < 8:
        raise ValueError("Password length must be at least 8.")
    if length > 128:
        raise ValueError("Password length must be at most 128.")

    pool = _build_pool()
    required = _required_chars()

    # Fill the rest randomly
    rest = [secrets.choice(pool) for _ in range(length - len(required))]
    chars = required + rest

    # Shuffle using secrets (Fisher-Yates)
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]

    return "".join(chars)
