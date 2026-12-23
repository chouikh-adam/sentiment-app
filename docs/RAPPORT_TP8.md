# Rapport du TP 8
Binôme : Adam Chouikh (travail individuel) · 23/12/2026

Le kit étudiant du TP 8 n'était pas disponible : le pipeline (`tp8/pipeline.py`, `tp8/lancer.py`,
`tp8/Dockerfile`) a été écrit d'après la démarche à suivre, avec KFP 2.18.3 exécuté en local
(`kfp.local.SubprocessRunner`) dans l'image `tp8-kfp`. Les données sont `data/demo_reviews.csv`
du dépôt (290 avis) et non celles du kit : les F1 diffèrent donc des valeurs annoncées (0,8445 / 0,8368 / 0,7693).

## Graphe du pipeline
```
preparer ──► entrainer (ParallelFor ngram_max = 1, 2, 3, 4) ──► choisir ──► lire_f1
                                                                  │
                                         F1 >= seuil ? ── oui ──► promouvoir (champion)
                                                        └─ non ──► signaler_refus
```

## T1 : sortie du pipeline au seuil 0,80
```
train : 217 avis, test : 73 avis
ngram_max = 1 : F1 macro = 0.8353
ngram_max = 2 : F1 macro = 0.863
ngram_max = 3 : F1 macro = 0.8902
ngram_max = 4 : F1 macro = 0.9178
Meilleur F1 : 0.9178
Modèle promu (F1 = 0.9178)
Durée : 15.7 s
```
Avec ces données, les n-grammes plus longs donnent un meilleur F1 (contrairement aux données du kit).

## T2 : compilation
`python pipeline.py` écrit `pipeline.yaml` : 6 lignes `image:` (6 composants : preparer, entrainer,
choisir, lire_f1, promouvoir, signaler_refus) et 2 lignes `condition:` (la branche `If` et la branche `Else`).

## T3 / T5 : refus au seuil 0,95 avec le composant `signaler_refus`
```
Meilleur F1 : 0.9178
Refus : F1 = 0.9178, sous le seuil 0.95
Durée : 12.6 s
```
Le seuil de 0,85 du TP ne provoque pas de refus avec ces données (meilleur F1 0,9178) : le refus est testé à 0,95.
Sans `signaler_refus`, le pipeline finit en `SUCCESS` sans rien dire : en production, personne ne
saurait qu'aucun modèle n'a été promu. Le composant ajouté dans `dsl.Else()` rend ce refus visible.
Promotion et refus ne s'affichent jamais ensemble (vérifié aux deux seuils).

## T4 : cache
Non mesuré : l'exécution locale de `lancer.py` relance toutes les étapes à chaque fois (15,7 s puis 12,6 s).
