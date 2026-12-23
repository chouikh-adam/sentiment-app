# TP8 : image d'exécution du pipeline Kubeflow en local (sans cluster).
FROM python:3.12-slim
ENV PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
# Le code n'est pas copié : le dossier tp8 est monté sur /app au lancement.
CMD ["python", "lancer.py"]
