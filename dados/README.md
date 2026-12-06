# Dados

## Fonte

L. A. Zahra, V. A. Ekachandra, A. P. Arsandhi e V. J. L. Engel, "Dataset for Food Waste Risk Prediction and Shopping Recommendation". Zenodo, 22 out. 2026. doi: [10.5281/zenodo.23565261](https://doi.org/10.5281/zenodo.23565261).

| Item | Valor |
|---|---|
| URL do registro | https://zenodo.org/records/23565261 |
| Arquivo | `final_food_waste_dataset_v2.zip` (20,3 MB), que contém `final_food_waste_dataset_v2.csv` (220,8 MB) |
| MD5 do `.zip` | `8c86eabcb153321d1cbefec7198afae6` |
| Licença | Creative Commons Attribution 4.0 International (CC-BY-4.0) |
| Acesso | aberto |
| Data de acesso | 06/12/2026 |
| Dimensões | 1.615.904 linhas, 20 colunas |

Segundo a descrição no Zenodo, os autores integraram quatro bases públicas (Instacart Online Grocery Basket Analysis, Dunnhumby – The Complete Journey, USDA FoodKeeper e Food Expiry Tracker) e publicaram apenas a versão pré-processada.

## Como obter

O CSV não é versionado porque tem mais de 10 MB. O notebook `notebooks/01_coleta.ipynb` baixa o `.zip` do Zenodo, confere o MD5 e extrai o CSV nesta pasta.

Para baixar manualmente:

```bash
curl -L -o dados/final_food_waste_dataset_v2.zip "https://zenodo.org/api/records/23565261/files/final_food_waste_dataset_v2.zip/content"
```

```bash
unzip dados/final_food_waste_dataset_v2.zip -d dados/
```

## Colunas

Os autores não publicaram um dicionário de dados. A tabela registra o que foi verificado nos próprios dados (notebook 02) e o uso de cada coluna no projeto.

| Coluna | Tipo | Uso no projeto | Observação verificada nos dados |
|---|---|---|---|
| `household_key` | inteiro | separação treino/teste | identificador do domicílio (2.500 distintos) |
| `PRODUCT_ID` | inteiro | removida | identificador do produto (33.291 distintos) |
| `COMMODITY_DESC` | texto | entrada | tipo de produto (59 distintos) |
| `final_category` | texto | entrada | categoria de alimento (10 distintas) |
| `QUANTITY` | inteiro | removida (vazamento) | quantidade comprada |
| `SALES_VALUE` | decimal | removida (vazamento) | igual a `average_spending_per_item` × `QUANTITY` |
| `DAY` | inteiro | entrada | dia da compra, de 1 a 711 |
| `estimated_shelf_life` | inteiro | removida (vazamento) | validade estimada em dias; um único valor por categoria |
| `quantity_level` | texto | removida (vazamento) | faixas de `QUANTITY`: 0–1 Low, 2–3 Medium, 4 ou mais High |
| `waste_risk` | texto | removida (vazamento) | correspondência de um para um com o alvo |
| `shopping_recommendation` | texto | **alvo** | três classes |
| `purchase_frequency` | inteiro | entrada | um único valor por domicílio |
| `waste_score` | decimal | removida (vazamento) | igual a `QUANTITY` / `estimated_shelf_life` |
| `category_risk_score` | inteiro | removida (redundante) | um único valor por categoria |
| `household_consumption_ratio` | decimal | removida (vazamento) | um único valor por combinação de domicílio e `QUANTITY` |
| `average_spending_per_item` | decimal | entrada | preço unitário (`SALES_VALUE` / `QUANTITY`) |
| `category_purchase_frequency` | inteiro | entrada | um único valor por combinação de domicílio e categoria |
| `unique_category_count` | inteiro | entrada | um único valor por domicílio |
| `purchase_interval` | decimal | entrada | ausente na primeira linha de cada domicílio |
| `average_purchase_interval` | decimal | entrada | um único valor por domicílio |

## Arquivos gerados

A pasta `dados/processado/` é criada pelos notebooks e também não é versionada.

| Arquivo | Gerado por | Conteúdo |
|---|---|---|
| `processado/dados_limpos.parquet` | notebook 02 | dados limpos, só com as colunas usadas |
| `processado/teste.parquet` | notebook 04 | conjunto de teste (20% dos domicílios) |
