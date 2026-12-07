# Vale a pena comprar? Previsão de recomendação de compra de alimentos pelo risco de desperdício

Trabalho Final de Ciência de Dados — UNIUBE — Prof. Iago Vargas

### Alunos
- Joaquim Brasiliano Gonçalves - 5173752
- Nicolas Catelan - 5172548

### Problema

Dado um produto alimentício e o histórico de compras de um domicílio, é possível prever se vale a pena comprá-lo, ou se a compra tem risco de virar desperdício?

A tarefa é de **classificação supervisionada com três classes**, definidas pela coluna `shopping_recommendation` do dataset:

| Classe | Significado | % das compras |
|---|---|---|
| `Safe to Purchase` | compra segura | 86,6% |
| `Buy Moderate Quantity` | comprar em quantidade moderada | 11,6% |
| `Reduce Purchase Quantity` | reduzir a quantidade | 1,8% |

**Ponto central do projeto:** o alvo não é uma observação, é uma regra calculada pelos autores do dataset a partir da quantidade comprada e da validade da categoria. Oito colunas que entregam essa regra, direta ou indiretamente, foram removidas (detalhes no notebook 02). O modelo prevê a recomendação só com informações disponíveis **antes** da compra: categoria, tipo de produto, preço unitário e histórico do domicílio.

### Fonte dos dados

[1] L. A. Zahra, V. A. Ekachandra, A. P. Arsandhi, and V. J. L. Engel, "Dataset for Food Waste Risk Prediction and Shopping Recommendation". Zenodo, Oct. 22, 2026. doi: [10.5281/zenodo.23565261](https://doi.org/10.5281/zenodo.23565261).

| Item | Valor |
|---|---|
| Licença | Creative Commons Attribution 4.0 International (CC-BY-4.0) |
| Data de acesso | 06/12/2026 |
| Dimensões | 1.615.904 linhas, 20 colunas |
| Download | [final_food_waste_dataset_v2.zip](https://zenodo.org/api/records/23565261/files/final_food_waste_dataset_v2.zip/content) (20,3 MB) |

O CSV tem 220,8 MB e por isso **não está versionado**. O notebook 01 faz o download automaticamente. Mais detalhes, incluindo a tabela de colunas, em [dados/README.md](dados/README.md).

**O que foi limpo** (notebook 02):

- remoção de 5.286 linhas com quantidade ou valor zero (0,33%);
- remoção de 2.237 linhas duplicadas (0,14%);
- preenchimento com 0 dos valores ausentes de `purchase_interval`, que ocorrem só na primeira compra de cada domicílio;
- remoção das colunas com vazamento de dados: `waste_risk`, `waste_score`, `quantity_level`, `QUANTITY`, `estimated_shelf_life`, `household_consumption_ratio`, `SALES_VALUE` e `category_risk_score`;
- outliers mantidos, com transformação `log1p` nas variáveis assimétricas.

Restaram 1.608.381 linhas (99,53% do total) e 9 variáveis de entrada.

### Reproduzir o projeto

O projeto foi desenvolvido com Python 3.14. É preciso ter cerca de 4 GB de memória livre e conexão com a internet na primeira execução, para o download dos dados.

1. Clonar o repositório e entrar na pasta:

```bash
git clone https://github.com/JoaquimBra/trabalho-ciencia-dados.git
```

```bash
cd trabalho-ciencia-dados
```

2. Criar o ambiente virtual e instalar as dependências:

```bash
python -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

No Windows, o comando de ativação é `.venv\Scripts\activate`.

3. Executar os notebooks **nesta ordem**, pelo Jupyter (`jupyter notebook`) ou pela linha de comando:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/01_coleta.ipynb
```

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/02_limpeza_preprocessamento.ipynb
```

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/03_eda.ipynb
```

```bash
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 notebooks/04_modelagem.ipynb
```

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/05_avaliacao_conclusoes.ipynb
```

| Notebook | O que faz | Gera |
|---|---|---|
| `01_coleta` | baixa o dataset do Zenodo e registra os metadados | `dados/final_food_waste_dataset_v2.csv` |
| `02_limpeza_preprocessamento` | identifica o vazamento, limpa e seleciona variáveis | `dados/processado/dados_limpos.parquet` |
| `03_eda` | estatísticas descritivas e 5 visualizações | figuras em `outputs/` |
| `04_modelagem` | separa treino e teste, compara dois algoritmos, salva o melhor | `modelos/modelo.joblib` |
| `05_avaliacao_conclusoes` | métricas no teste, interpretação e conclusões | `outputs/metricas.json` |

O notebook 04 é o mais demorado: levou cerca de 5 minutos em uma máquina com 12 núcleos.

4. Gerar previsões para dados novos com o modelo salvo:

```bash
python src/predict.py
```

Sem argumentos, o script roda com dois produtos de exemplo. Para usar um arquivo próprio, com as colunas listadas em `FEATURES` ([src/config.py](src/config.py)):

```bash
python src/predict.py entrada.csv saida.csv
```

O modelo treinado (`modelos/modelo.joblib`, 5 MB) está versionado, então o passo 4 funciona sem reexecutar os notebooks, desde que a versão do scikit-learn seja a do `requirements.txt`.

### Resultados

Avaliação no conjunto de teste: 329.594 compras de 500 domicílios que não participaram do treino. A métrica principal é o F1 macro, porque a acurácia engana em classes desbalanceadas (responder sempre `Safe to Purchase` dá 86,7% de acurácia).

| Modelo | F1 macro | Acurácia balanceada |
|---|---|---|
| Referência (sempre `Safe to Purchase`) | 0,310 | 0,333 |
| Regressão logística (validação cruzada) | 0,425 | 0,627 |
| **Floresta aleatória (validação cruzada)** | **0,437** | **0,630** |
| **Floresta aleatória (teste)** | **0,443** | **0,635** |

- **O alvo do dataset é uma regra.** `shopping_recommendation` é calculada a partir da quantidade comprada e da validade da categoria. Identificar e remover as colunas que entregam essa regra foi a decisão mais importante do projeto.
- **O modelo supera a referência, mas com desempenho modesto.** A floresta aleatória teve F1 macro de 0,443 no teste, contra 0,310 da referência. O resultado no teste ficou próximo do obtido na validação cruzada (0,437).
- **O "pode comprar" é confiável.** Quando o modelo prevê `Safe to Purchase`, acerta em 98,2% das vezes, e nenhuma compra de categoria de validade longa foi sinalizada por engano.
- **O alerta de risco é sensível e pouco preciso.** O modelo sinaliza 91,5% das compras de risco, mas só 32,4% dos alertas estão certos. Serve como triagem ("confira a quantidade"), não como veredito.
- **O modelo usa o produto, não o domicílio.** Categoria, preço unitário e tipo de produto respondem por praticamente toda a capacidade de previsão. As variáveis de histórico do domicílio têm importância próxima de zero.

![Matriz de confusão](outputs/07_matriz_confusao.png)

Todas as figuras e tabelas estão em [outputs/](outputs/).

### Limitações e trabalhos futuros

**Limitações**

- **Alvo sintético:** mede o risco segundo uma regra dos autores do dataset, não o desperdício que de fato ocorreu.
- **A informação que define o alvo foi removida:** sem a quantidade, restam indicadores indiretos. Nas categorias perecíveis, o F1 macro cai para 0,345.
- **Validade única por categoria:** todo laticínio tem 7 dias e toda fruta tem 10.
- **Histórico agregado:** as variáveis do domicílio têm um valor por domicílio, calculado sobre todo o período.
- **Sem dicionário de dados:** o significado das colunas foi inferido dos nomes e de verificações nos dados.
- **Sem ajuste de hiperparâmetros:** os dois algoritmos foram comparados com uma configuração fixa cada.

**Trabalhos futuros**

- Prever a quantidade que o domicílio costuma comprar de cada tipo de produto (regressão) e aplicar a regra de validade sobre essa previsão.
- Criar variáveis de histórico por domicílio e produto, calculadas só com compras anteriores.
- Ajustar o ponto de decisão do alerta, usando as probabilidades do modelo.
- Testar outros algoritmos, como *gradient boosting*, com busca de hiperparâmetros.
- Validar com dados de desperdício observado.

### Estrutura do repositório

```
trabalho-ia/
├── README.md
├── requirements.txt
├── dados/
│   └── README.md            # origem dos dados, licença, data de acesso e colunas
├── notebooks/
│   ├── 01_coleta.ipynb
│   ├── 02_limpeza_preprocessamento.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_modelagem.ipynb
│   └── 05_avaliacao_conclusoes.ipynb
├── src/
│   ├── config.py            # caminhos, listas de colunas e estilo dos gráficos
│   └── predict.py           # carrega o modelo e gera previsões
├── modelos/
│   └── modelo.joblib        # pipeline treinado (pré-processamento + floresta aleatória)
└── outputs/                 # figuras, tabelas e métricas
```
