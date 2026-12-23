@echo off
cd /d "%~dp0"
set LOG=%~dp0verifier_tp6_tp7.log
echo ==== %date% %time% ==== > "%LOG%"
call .venv\Scripts\activate.bat
echo [A] (eval deja faite) >> "%LOG%"
rem eval deja faite >> "%LOG%" 2>&1
echo [B] Docker Desktop >> "%LOG%"
docker info >nul 2>&1 || start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
for /l %%i in (1,1,36) do (docker info >nul 2>&1 && goto dockerok) & timeout /t 5 >nul
echo Docker ne demarre pas >> "%LOG%"
goto fin
:dockerok
echo Docker pret >> "%LOG%"
docker build -t sentiment-api:v3 . >> "%LOG%" 2>&1
docker image ls sentiment-api >> "%LOG%" 2>&1
echo [C] Test de reception TP6 >> "%LOG%"
python scripts\smoke_test.py >> "%LOG%" 2>&1
:fin
echo ==== FIN %date% %time% ==== >> "%LOG%"
echo Termine.
