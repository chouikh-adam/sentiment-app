@echo off
cd /d "%~dp0"
set LOG=%~dp0journal.txt
echo ==== %date% %time% ==== > "%LOG%"
docker info >nul 2>&1 || start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
for /l %%i in (1,1,36) do (docker info >nul 2>&1 && goto ok) & timeout /t 5 >nul
:ok
echo [T0] build >> "%LOG%"
docker build -t tp8-kfp . >> "%LOG%" 2>&1
docker image ls tp8-kfp >> "%LOG%" 2>&1
echo [T1] seuil 0.80 >> "%LOG%"
docker run --rm -v "%CD%:/app" tp8-kfp python lancer.py 0.80 >> "%LOG%" 2>&1
echo [T3-T5] seuil 0.95 >> "%LOG%"
docker run --rm -v "%CD%:/app" tp8-kfp python lancer.py 0.95 >> "%LOG%" 2>&1
echo [T2] compilation >> "%LOG%"
docker run --rm -v "%CD%:/app" tp8-kfp python pipeline.py >> "%LOG%" 2>&1
findstr /c:"image:" /c:"condition:" pipeline.yaml >> "%LOG%" 2>&1
echo ==== FIN >> "%LOG%"
echo Termine.
