"""Caminhos, listas de colunas e estilo de gráficos compartilhados pelos notebooks e pelo predict.py."""

from pathlib import Path

# --- Caminhos -----------------------------------------------------------------
RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / "dados"
BRUTO = DADOS / "final_food_waste_dataset_v2.csv"
PROCESSADO = DADOS / "processado"
LIMPO = PROCESSADO / "dados_limpos.parquet"
TESTE = PROCESSADO / "teste.parquet"
MODELOS = RAIZ / "modelos"
MODELO = MODELOS / "modelo.joblib"
OUTPUTS = RAIZ / "outputs"

# --- Fonte dos dados (Zenodo, doi:10.5281/zenodo.23565261) ---------------------
URL_ZIP = "https://zenodo.org/api/records/23565261/files/final_food_waste_dataset_v2.zip/content"
MD5_ZIP = "8c86eabcb153321d1cbefec7198afae6"

# --- Colunas ------------------------------------------------------------------
ALVO = "shopping_recommendation"
GRUPO = "household_key"  # usado só para separar treino e teste por domicílio

# Ordem das classes: do menor para o maior risco de desperdício.
CLASSES = ["Safe to Purchase", "Buy Moderate Quantity", "Reduce Purchase Quantity"]

# Colunas que entregam o alvo diretamente (o alvo é uma regra calculada a partir delas).
VAZAMENTO_DIRETO = ["waste_risk", "waste_score", "quantity_level", "QUANTITY", "estimated_shelf_life"]
# Colunas a partir das quais a quantidade comprada pode ser recalculada.
VAZAMENTO_INDIRETO = ["household_consumption_ratio", "SALES_VALUE"]
# Coluna que é função exata de final_category.
REDUNDANTES = ["category_risk_score"]
# Identificadores: não são usados como variáveis de entrada.
IDS = ["household_key", "PRODUCT_ID"]

CATEGORICAS = ["final_category", "COMMODITY_DESC"]
# Numéricas muito assimétricas: recebem log1p antes do escalonamento.
NUMERICAS_LOG = [
    "average_spending_per_item",
    "purchase_frequency",
    "category_purchase_frequency",
    "purchase_interval",
    "average_purchase_interval",
]
NUMERICAS_LIN = ["DAY", "unique_category_count"]
NUMERICAS = NUMERICAS_LOG + NUMERICAS_LIN
FEATURES = CATEGORICAS + NUMERICAS

SEMENTE = 42

# --- Estilo dos gráficos ------------------------------------------------------
# Uma cor fixa por classe, em todos os gráficos.
CORES = {
    "Safe to Purchase": "#2a78d6",
    "Buy Moderate Quantity": "#eb6834",
    "Reduce Purchase Quantity": "#1baf7a",
}
COR_UNICA = "#2a78d6"
TINTA = "#0b0b0b"
TINTA_SECUNDARIA = "#52514e"
GRADE = "#e1e0d9"
EIXO = "#c3c2b7"
SUPERFICIE = "#fcfcfb"


def aplicar_estilo():
    """Configura o matplotlib com o estilo usado em todos os gráficos do projeto."""
    import matplotlib as mpl

    mpl.rcParams.update(
        {
            "figure.facecolor": SUPERFICIE,
            "axes.facecolor": SUPERFICIE,
            "savefig.facecolor": SUPERFICIE,
            "figure.dpi": 110,
            "savefig.dpi": 150,
            "savefig.bbox": "tight",
            "axes.edgecolor": EIXO,
            "axes.labelcolor": TINTA_SECUNDARIA,
            "axes.titlecolor": TINTA,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": GRADE,
            "grid.linewidth": 0.8,
            "xtick.color": TINTA_SECUNDARIA,
            "ytick.color": TINTA_SECUNDARIA,
            "text.color": TINTA,
            "legend.frameon": False,
            "font.size": 10,
        }
    )
