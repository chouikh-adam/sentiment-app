"""TP5 : trois essais (ngram_max 1, 2, 3) suivis dans MLflow, pour les comparer dans l'interface.

Usage : MLFLOW_TRACKING_URI=http://localhost:5000 python src/train_mlflow.py
"""
import os

import mlflow
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000"))
mlflow.set_experiment("sentiment-tp5")

df = pd.read_csv("data/demo_reviews.csv").dropna()
tr, te = train_test_split(df, test_size=0.25, random_state=42, stratify=df["label"])

for n in (1, 2, 3):
    with mlflow.start_run(run_name=f"ngram_max={n}"):
        modele = make_pipeline(TfidfVectorizer(ngram_range=(1, n)), LogisticRegression(max_iter=1000))
        modele.fit(tr["review"], tr["label"])
        pred = modele.predict(te["review"])
        f1 = f1_score(te["label"], pred, average="macro")
        mlflow.log_params({"ngram_max": n, "modele": "tfidf-logreg", "n_train": len(tr)})
        mlflow.log_metrics({"f1_macro": f1, "accuracy": accuracy_score(te["label"], pred)})
        print(f"ngram_max = {n} : F1 macro = {f1:.4f}")
