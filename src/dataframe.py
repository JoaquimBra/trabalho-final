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

# Estratégia A — REMOÇÃO: descarta qualquer linha com ao menos 1 ausente
df_drop = df.dropna()

# Estratégia B — IMPUTAÇÃO: mediana nas numéricas, moda nas categóricas
df_imput = df.copy()
for col in df_imput.select_dtypes('number'):          # colunas numéricas
    df_imput[col] = df_imput[col].fillna(df_imput[col].median())
for col in df_imput.select_dtypes(exclude='number'):  # colunas categóricas
    df_imput[col] = df_imput[col].fillna(df_imput[col].mode()[0])

# Comparação: quantas linhas sobraram e quantos ausentes restaram?
print('Original :', df.shape, '| ausentes:', df.isnull().sum().sum())
print('dropna   :', df_drop.shape, '| ausentes:', df_drop.isnull().sum().sum())
print('imputado :', df_imput.shape, '| ausentes:', df_imput.isnull().sum().sum())
print(f'\nA remoção descartou {len(df) - len(df_drop)} linhas '
      f'({(len(df)-len(df_drop))/len(df):.1%} do total).')


