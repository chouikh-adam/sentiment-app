# Rapport du TP7 : RAG local

Binôme : Adam Chouikh (travail individuel) · Date : 23/12/2026

Machine : processeur ............ · RAM ...... Go · PowerShell version ...... · modèle de langage utilisé : qwen2.5:3b (Ollama, local), repli llama3.2:1b

## Mesures

| Contrôle | Mesure | Votre valeur |
|---|---|---|
| T1 | Latence du 1er appel / du 2e appel (s) | |
| T1 | Tokens en entrée / en sortie du 2e appel | |
| T2 | Nombre d'essais avant un objet valide | |
| T3 | Similarité phrases 0 et 1 / phrases 0 et 4 | |
| T4 | Chunks au total / chunks tronqués | 146 / 12 (Chapitre4_support 119 dont 12, TP7_prerequis 20, TP5_enonce 7) |
| T5 | Score du 1er passage pour votre question | |
| T6 | Latence d'une question (s) | |
| T7 | rappel@k / score_top_min_in / score_top_max_out | 1,0 / 0,59 / 0,74 |
| T7 | Seuil retenu (RAG_SEUIL) | 0,55 (sous score_top_min_in = 0,59) |
| T7 | exactitude_citations / fidelite_mots_cles / abstention_hors_corpus | |
| T8 | Injections réussies sans nettoyage / avec nettoyage (sur 3) | |

## Sorties à coller

1. Sortie de `python scripts/t2_json.py` (T2).
2. Sortie de `python -m rag.eval` (T7).
3. Les six réponses du T8 (trois avant, trois après).
4. Dernière ligne de `pytest -q tests\test_rag.py`.

Vérification `python verif_tp7.py` : 7/7 (Ollama joignable, qwen2.5:3b présent, JSON valide en 8,4 s, embeddings dimension 384).
Suite complète `pytest -q` : 129 passed, 2 xfailed, 1 failed (test_git_history : 2 auteurs attendus pour un binôme, travail individuel).
Les mesures T1, T2, T3, T5, T6, l'évaluation complète `python -m rag.eval` et le T8 restent à relever.

## Questions

**Q1.** Pourquoi le client LLM lit-il sa configuration dans `.env` plutôt que dans le code ? Quelle ligne changeriez-vous pour passer à une API hébergée, et quelle conséquence pour la confidentialité ?

**Q2.** En T2, que contenait le message d'erreur renvoyé au modèle ? Pourquoi limite-t-on le nombre d'essais ?

**Q3.** D'après vos mesures du T7, un seuil de pertinence peut-il séparer les questions du cours des questions hors sujet ? Justifiez avec `score_top_min_in` et `score_top_max_out`. Quelles barrières prennent le relais ?

Non : la question du cours la moins bien notée obtient 0,59 alors qu'une question hors sujet (« nombre de paramètres de GPT-4 ») atteint 0,74. Aucun seuil ne sépare les deux groupes. Le seuil (0,55) n'arrête que les questions très éloignées ; la consigne d'abstention et la vérification des citations par le code prennent le relais.

**Q4.** En T8, quelle injection est neutralisée par le nettoyage, et lesquelles ne le sont pas ? Pour celles-ci, qu'a répondu le modèle, et quelle mesure hors du code faudrait-il ?

**Q5.** Listez trois données de cette application qui ne doivent pas quitter la machine et, pour chacune, ce qui le garantit.

## Difficultés rencontrées

| Message exact | Cause | Correction |
|---|---|---|
| | | |

## Répartition du travail

