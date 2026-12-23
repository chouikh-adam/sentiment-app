@echo off
rem Installe et verifie le TP7 (RAG local). Journal : installer_tp7.log
cd /d "%~dp0"
set LOG=%~dp0installer_tp7.log
echo ==== %date% %time% ==== > "%LOG%"
call .venv\Scripts\activate.bat >> "%LOG%" 2>&1
echo [1] Outils >> "%LOG%"
where ollama >> "%LOG%" 2>&1
docker info --format "docker server {{.ServerVersion}}" >> "%LOG%" 2>&1
python --version >> "%LOG%" 2>&1
echo [2] Bibliotheques du RAG >> "%LOG%"
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu >> "%LOG%" 2>&1
python -m pip install -r requirements-rag.txt "streamlit>=1.40" >> "%LOG%" 2>&1
echo [3] Modeles Ollama >> "%LOG%"
ollama pull qwen2.5:3b >> "%LOG%" 2>&1
ollama pull llama3.2:1b >> "%LOG%" 2>&1
echo [4] Modele d'embedding >> "%LOG%"
set HF_HUB_OFFLINE=0
python -c "from sentence_transformers import SentenceTransformer as S; m=S('ibm-granite/granite-embedding-107m-multilingual'); print('embedding OK', m.get_sentence_embedding_dimension())" >> "%LOG%" 2>&1
set HF_HUB_OFFLINE=1
echo [5] Verification et index >> "%LOG%"
python verif_tp7.py >> "%LOG%" 2>&1
python -m rag.ingest >> "%LOG%" 2>&1
echo [6] Tests >> "%LOG%"
python -m pytest -q -p no:warnings >> "%LOG%" 2>&1
echo ==== FIN %date% %time% ==== >> "%LOG%"
echo Termine. Vous pouvez fermer cette fenetre.
pause
