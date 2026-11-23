from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
   "dataset/final_food_waste_dataset_v2.csv",
    sep=",",
    decimal=".",
    encoding="latin-1",
    na_values=["NaN","NA", "-", "?", ""]
)
print(df.head())

print('Dimensões (linhas, colunas):', df.shape)
print('Colunas:', list(df.columns))
# df.describe(include='all') 
print('\nLinhas duplicadas:', df.duplicated().sum())

# Percentual de ausência por coluna
pct_col = (df.isnull().mean() * 100).round(1).sort_values(ascending=False)
print('% de valores ausentes por coluna:')
print(pct_col)

# Quantas LINHAS têm ao menos um valor ausente?
linhas_com_na = df.isnull().any(axis=1).sum()
print(f'\nLinhas com ao menos 1 ausente: {linhas_com_na} de {len(df)} '
      f'({linhas_com_na/len(df):.1%})')

# Comparação: quantas linhas sobraram e quantos ausentes restaram?
print('Original :', df.shape, '| ausentes:', df.isnull().sum().sum())

# Estratégia A — REMOÇÃO: descarta qualquer linha com ao menos 1 ausente
df = df.dropna()
print('dropna   :', df.shape, '| ausentes:', df.isnull().sum().sum())
print(f'\nA remoção descartou {len(df) - len(df)} linhas '
      f'({(len(df)-len(df))/len(df):.1%} do total).')

print(df['shopping_recommendation'].unique())

# https://share.gemini.google/SuyItMIbj1vs