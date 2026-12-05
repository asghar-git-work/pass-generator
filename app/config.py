"""Configuration loaded from environment variables."""
import os


class Config:
    PASSWORD_LENGTH = int(os.getenv("PASSWORD_LENGTH", "16"))
    OUTPUT_FILE = os.getenv("OUTPUT_FILE", "passwords.txt")
    USE_SYMBOLS = os.getenv("USE_SYMBOLS", "1") == "1"
    USE_DIGITS = os.getenv("USE_DIGITS", "1") == "1"
    USE_UPPER = os.getenv("USE_UPPER", "1") == "1"

