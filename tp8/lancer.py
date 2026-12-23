"""Exécute le pipeline en local (sans cluster) : python lancer.py [seuil] [--cache]"""
import sys
import time
from pathlib import Path

from kfp import local
from pipeline import pipeline_sentiment

seuil = next((float(a) for a in sys.argv[1:] if not a.startswith("--")), 0.80)
cache = "--cache" in sys.argv
local.init(runner=local.SubprocessRunner(use_venv=False),
           pipeline_root=str(Path("local_outputs").resolve()))
debut = time.time()
pipeline_sentiment(source=str(Path("data/demo_reviews.csv").resolve()), seuil=seuil)
print(f"Durée : {time.time() - debut:.1f} s (seuil {seuil}, cache {'oui' if cache else 'non'})")
