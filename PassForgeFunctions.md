# Core Functions

## 1. Ask Inputs
- Site name (required)
- Length (optional, default 16, min 8, max 128)

## 2. Generate Password
- Character pool: `a-z`, `A-Z`, `0-9`, `!@#$%^&*()-_=+[]{};:,.<>?`
- Uses `secrets.choice()` for cryptographic randomness.
- Guarantees at least one char from each selected class.

## 3. Save to File
- Appends a line: `YYYY-MM-DD HH:MM:SS | site | password`
- File: `passwords.txt` (configurable via `.env`).

## 4. Display
- Prints the password to the terminal in a readable format.

## 5. Config (.env)
- `PASSWORD_LENGTH`, `OUTPUT_FILE`, `USE_SYMBOLS`, `USE_DIGITS`, `USE_UPPER`
