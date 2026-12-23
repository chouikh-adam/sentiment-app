@echo off
cd /d "%~dp0"
set LOG=%~dp0lancer_mlflow.log
echo ==== %date% %time% ==== > "%LOG%"
docker compose --profile tracking up -d mlflow >> "%LOG%" 2>&1
for /l %%i in (1,1,24) do (curl -s -o nul http://localhost:5000/health && goto pret) & timeout /t 5 >nul
echo MLflow ne repond pas >> "%LOG%"
docker compose ps -a >> "%LOG%" 2>&1
docker compose logs mlflow --tail 40 >> "%LOG%" 2>&1
goto fin
:pret
echo MLflow pret >> "%LOG%"
docker run --rm --network sentiment-app_backend -e MLFLOW_TRACKING_URI=http://mlflow:5000 -v "%CD%:/app" -w /app python:3.12-slim sh -c "pip install -q mlflow==3.4.0 scikit-learn pandas && python src/train_mlflow.py" >> "%LOG%" 2>&1
:fin
echo ==== FIN >> "%LOG%"
start http://localhost:5000
