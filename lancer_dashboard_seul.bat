@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
python -m streamlit run dashboard\app.py --server.port 8503 --server.headless true
