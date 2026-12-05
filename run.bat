@echo off
setlocal
cd /d "%~dp0app"

if not exist ".venv" (
    python -m venv .venv
)
call .venv\Scripts\activate.bat

python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt

if not exist ".env" (
    copy .env.example .env >nul
)

python app.py
endlocal
