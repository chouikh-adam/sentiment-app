# Rapport de TP6 : conteneuriser l'API et la déployer avec Docker Compose

Binôme : Adam Chouikh (travail individuel)   Date : 23/12/2026

Remplissez ce fichier au fil du TP (contrôles T3 à T12). Les valeurs servent à répondre aux questions de la fin.

## 1. Mesures

| Mesure | Valeur | Contrôle |
|---|---|---|
| Contexte envoyé à Docker, build v1 sans .dockerignore | | T3 |
| Contexte envoyé à Docker, build v1 avec .dockerignore | | T3 |
| Fichier .env visible dans l'image v1 construite sans .dockerignore (oui/non) | | T3 |
| Taille de l'image v1 | | T4 |
| Temps de build v1 à froid (s) | | T4 |
| Temps de build v1 après modification de api/main.py (s) | | T4 |
| Taille de l'image v2 | | T5 |
| Temps de build v2 à froid (s) | | T5 |
| Temps de build v2 après modification de api/main.py (s) | | T5 |
| Temps de build v2 après modification de requirements-api.txt (s) | | T5 |
| Taille de l'image v3 (multi-étapes) | 607 Mo sur disque (142 Mo de contenu), `docker image ls sentiment-api` | T7 |

## 2. Test de réception

Collez ici la sortie complète de `python scripts/smoke_test.py` (contrôle T12).

```
1) Démarrage : docker compose up -d --wait --wait-timeout 180 --build
  [OK    ] docker compose up --wait (services healthy)
2) API
  [OK    ] GET /health répond 200 (code 200)
  [OK    ] l'API annonce son modèle ({"status":"OK","model":"tfidf-logreg (TP2, models/sentiment.joblib)"})
  [OK    ] POST /predict avis positif (pas NEGATIVE) ({"label":"POSITIVE","score":0.777,"text":"Livraison rapide, produit conforme, tr)
  [OK    ] POST /predict avis négatif (pas POSITIVE) ({"label":"NEGATIVE","score":0.7465,"text":"Produit cassé et service injoignable,)
  [OK    ] POST /predict texte vide refusé (422) (code 422)
3) Interface
  [OK    ] Streamlit répond (/_stcore/health) (code 200)
4) Hygiène de l'image
  [OK    ] l'API ne tourne pas en root (uid 10001)
  [OK    ] aucun .env dans l'image
5) Arrêt : docker compose down
Résultat : 9/9 vérifications réussies
```

Tests de conformité : `pytest -q tests/test_tp6_conformite.py` → 20 passed.
Les mesures v1 et v2 (T3 à T5) n'ont pas été relevées : seule la version finale v3 a été construite.

## 3. Réponses aux questions

1.
2.
3.
4.
5.

## 4. Difficultés rencontrées

| Symptôme (message exact) | Cause | Correction |
|---|---|---|
| `ModuleNotFoundError: No module named 'rag'` au démarrage du conteneur | `api/main.py` importe le routeur du TP7, absent de l'image | `COPY rag ./rag` dans le Dockerfile et `RAG_ACTIVE=0` dans Compose |
| `FileNotFoundError: models/sentiment.joblib absent` dans le conteneur | `from sentiment_app import predict` donnait la fonction, pas le module : `MODEL_PATH` n'était pas appliqué | import du module par `importlib.import_module("sentiment_app.predict")` |
| `failed to connect to the docker API` | Docker Desktop n'était pas démarré | lancer Docker Desktop et attendre « Engine running » |

## 5. Extension (facultative)

Décrivez ce que vous avez fait et comment vous l'avez vérifié.

## 6. Répartition du travail

| Membre | Contributions |
|---|---|
| Adam Chouikh | Travail individuel : Dockerfile, .dockerignore, docker-compose.yml, configuration MODEL_PATH, tests |
