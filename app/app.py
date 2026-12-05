"""PassForge — CLI password generator."""
import os
import sys
from datetime import datetime

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from config import Config
from generator import generate_password


def _prompt_length() -> int:
    raw = input(f"Password length (default {Config.PASSWORD_LENGTH}): ").strip()
    if not raw:
        return Config.PASSWORD_LENGTH
    try:
        return int(raw)
    except ValueError:
        print("[!] Invalid number, using default.")
        return Config.PASSWORD_LENGTH


def _save(site: str, password: str) -> str:
    path = Config.OUTPUT_FILE
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{ts} | {site} | {password}\n"
    with open(path, "a", encoding="utf-8") as f:
        f.write(line)
    return os.path.abspath(path)


def main() -> int:
    print("=" * 40)
    print(" PassForge — Password Generator")
    print("=" * 40)

    site = input("Enter site name (e.g. github.com): ").strip()
    if not site:
        print("[!] Site name is required.")
        return 1

    length = _prompt_length()

    try:
        password = generate_password(length)
    except ValueError as e:
        print(f"[!] {e}")
        return 1

    print()
    print(f"[+] Generated password for {site}:")
    print(f"    {password}")

    path = _save(site, password)
    print(f"[+] Saved to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
