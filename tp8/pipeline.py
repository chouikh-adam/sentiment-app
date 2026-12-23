"""TP8 : pipeline Kubeflow qui automatise l'entraînement du TP5.

preparer -> entrainer (x ngram_max, ParallelFor) -> choisir -> promouvoir si F1 >= seuil, sinon signaler_refus.
Compilation seule : python pipeline.py  (écrit pipeline.yaml)
"""
from kfp import compiler, dsl
from kfp.dsl import Dataset, Input, Model, Output

IMAGE = "python:3.12-slim"
PAQUETS = ["pandas", "scikit-learn", "joblib"]


@dsl.component(base_image=IMAGE, packages_to_install=PAQUETS)
def preparer(source: str, train: Output[Dataset], test: Output[Dataset]):
    import pandas as pd
    from sklearn.model_selection import train_test_split

    df = pd.read_csv(source).dropna()
    df["review"] = df["review"].astype(str).str.strip()
    df = df[df["review"] != ""]
    tr, te = train_test_split(df, test_size=0.25, random_state=42, stratify=df["label"])
    tr.to_csv(train.path, index=False)
    te.to_csv(test.path, index=False)
    print(f"train : {len(tr)} avis, test : {len(te)} avis")


@dsl.component(base_image=IMAGE, packages_to_install=PAQUETS)
def entrainer(ngram_max: int, train: Input[Dataset], test: Input[Dataset]) -> float:
    import pandas as pd
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import f1_score
    from sklearn.pipeline import make_pipeline

    tr, te = pd.read_csv(train.path), pd.read_csv(test.path)
    modele = make_pipeline(TfidfVectorizer(ngram_range=(1, ngram_max)),
                           LogisticRegression(max_iter=1000))
    modele.fit(tr["review"], tr["label"])
    f1 = round(float(f1_score(te["label"], modele.predict(te["review"]), average="macro")), 4)
    print(f"ngram_max = {ngram_max} : F1 macro = {f1}")
    return f1


@dsl.component(base_image=IMAGE)
def choisir(f1s: list, ngrams: list) -> dict:
    meilleur = max(range(len(f1s)), key=lambda i: f1s[i])
    print(f"Meilleur F1 : {f1s[meilleur]}")
    return {"f1": float(f1s[meilleur]), "ngram_max": int(ngrams[meilleur])}


@dsl.component(base_image=IMAGE)
def lire_f1(choix: dict) -> float:
    return float(choix["f1"])


@dsl.component(base_image=IMAGE, packages_to_install=PAQUETS)
def promouvoir(choix: dict, train: Input[Dataset], champion: Output[Model]):
    import joblib
    import pandas as pd
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline

    tr = pd.read_csv(train.path)
    modele = make_pipeline(TfidfVectorizer(ngram_range=(1, int(choix["ngram_max"]))),
                           LogisticRegression(max_iter=1000))
    modele.fit(tr["review"], tr["label"])
    joblib.dump(modele, champion.path)
    print(f"Modèle promu (F1 = {choix['f1']})")


@dsl.component(base_image=IMAGE)
def signaler_refus(f1: float, seuil: float):
    print(f"Refus : F1 = {f1}, sous le seuil {seuil}")


NGRAMS = [1, 2, 3, 4]


@dsl.pipeline(name="pipeline-sentiment", description="TP5 automatisé : 4 essais, choix, promotion au seuil")
def pipeline_sentiment(source: str = "data/demo_reviews.csv", seuil: float = 0.80):
    prep = preparer(source=source)
    with dsl.ParallelFor(NGRAMS) as n:
        essai = entrainer(ngram_max=n, train=prep.outputs["train"], test=prep.outputs["test"])
    choix = choisir(f1s=dsl.Collected(essai.output), ngrams=NGRAMS)
    f1 = lire_f1(choix=choix.output)
    with dsl.If(f1.output >= seuil):
        promouvoir(choix=choix.output, train=prep.outputs["train"])
    with dsl.Else():
        signaler_refus(f1=f1.output, seuil=seuil)


if __name__ == "__main__":
    compiler.Compiler().compile(pipeline_sentiment, "pipeline.yaml")
    print("pipeline.yaml écrit")
