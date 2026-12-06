"""Carrega o modelo salvo e gera previsões de recomendação de compra para dados novos.

Uso pela linha de comando:

    python src/predict.py                      # roda com um exemplo embutido
    python src/predict.py entrada.csv          # imprime as previsões
    python src/predict.py entrada.csv saida.csv

Uso em código:

    from src.predict import prever
    resultado = prever(df)

O arquivo de entrada precisa ter as colunas listadas em FEATURES (src/config.py).
Colunas a mais são ignoradas.
"""

import sys
from pathlib import Path

import joblib
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.config import FEATURES, MODELO  # noqa: E402

# Dois produtos reais do dataset, comprados pelo mesmo domicílio no mesmo dia.
EXEMPLO = pd.DataFrame(
    [
        {
            "final_category": "pantry",
            "COMMODITY_DESC": "sald drsng/sndwch sprd",
            "average_spending_per_item": 3.99,
            "purchase_frequency": 1106,
            "category_purchase_frequency": 79,
            "purchase_interval": 0.0,
            "average_purchase_interval": 0.59276,
            "DAY": 51,
            "unique_category_count": 10,
        },
        {
            "final_category": "meat_and_eggs",
            "COMMODITY_DESC": "eggs",
            "average_spending_per_item": 1.09,
            "purchase_frequency": 1106,
            "category_purchase_frequency": 103,
            "purchase_interval": 0.0,
            "average_purchase_interval": 0.59276,
            "DAY": 51,
            "unique_category_count": 10,
        },
    ]
)


def carregar_modelo(caminho=MODELO):
    """Carrega o pipeline (pré-processamento + classificador) salvo pelo notebook 04."""
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"Modelo não encontrado em {caminho}. Execute o notebook 04_modelagem.ipynb primeiro.")
    return joblib.load(caminho)


def prever(dados, modelo=None):
    """Devolve os dados de entrada com a classe prevista e a probabilidade de cada classe.

    `dados` é um DataFrame com as colunas de FEATURES. Valores ausentes em
    `purchase_interval` são preenchidos com 0, como no notebook 02.
    """
    faltando = [c for c in FEATURES if c not in dados.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes na entrada: {faltando}")
    if modelo is None:
        modelo = carregar_modelo()

    X = dados[FEATURES].copy()
    X["purchase_interval"] = X["purchase_interval"].fillna(0)
    for c in ("final_category", "COMMODITY_DESC"):
        X[c] = X[c].astype(str)
    if X.isna().any().any():
        raise ValueError(f"Valores ausentes nas colunas: {X.columns[X.isna().any()].tolist()}")

    saida = dados.copy()
    saida["recomendacao_prevista"] = modelo.predict(X)
    probabilidades = pd.DataFrame(modelo.predict_proba(X), columns=[f"prob_{c}" for c in modelo.classes_], index=dados.index)
    return pd.concat([saida, probabilidades.round(4)], axis=1)


def main(argv):
    dados = pd.read_csv(argv[1]) if len(argv) > 1 else EXEMPLO
    resultado = prever(dados)
    if len(argv) > 2:
        resultado.to_csv(argv[2], index=False)
        print(f"{len(resultado)} previsões salvas em {argv[2]}")
    else:
        pd.set_option("display.width", 200)
        pd.set_option("display.max_columns", 30)
        print(resultado.to_string(index=False))


if __name__ == "__main__":
    main(sys.argv)
