# Predição de Demanda do Pronto-Socorro

Os dados deste estudo são **sintéticos**. O arquivo `data/raw/dataset_pronto_socorro.csv` não contém atendimentos reais de um pronto-socorro.

Este repositório contém um estudo de ciência de dados voltado para a predição de demanda em pronto-socorro. O objetivo é explorar, engenheirar features e construir modelos preditivos (regressão/classificação) para estimar a demanda e apoiar decisões operacionais.

**Sumário**

- **Descrição:** objetivo do projeto e escopo
- **Estrutura do repositório:** visão geral dos arquivos e pastas
- **Dados:** origem e formato dos dados brutos e processados
- **Notebooks:** sequência de análises e modelos
- **Como usar:** instruções para reproduzir o trabalho localmente
- **Resultados:** métricas dos notebooks
- **Limitações:** restrições do estudo e da previsão
- **Próximos passos:** sugestões de melhorias

**Descrição**

O projeto foca em técnicas de engenharia de features, avaliação de métricas e modelagem preditiva para estimar a demanda do pronto-socorro com base em dados históricos. É um repositório para estudo e experimentação, não um produto de produção.

**Estrutura do repositório**

- `data/raw/` : dados originais (ex.: `dataset_pronto_socorro.csv`)
- `data/processed/` : dados transformados prontos para modelagem
- `models/` : modelos treinados e salvos
- `notebooks/` : Jupyter notebooks com análise, modelagem e predição
	- `1 - Análise Exploratória.ipynb` : exploração inicial dos dados
	- `2 - Modelo Linear.ipynb` : implementação de um modelo linear básico
	- `2.1 - Modelo Linear + Features.ipynb` : adição de novas features
	- `2.2 - Modelo Linear Refinado.ipynb` : refinamentos e avaliação
	- `3 - Modelos Regulares.ipynb` : exploração de modelos com regularização
	- `4 - Modelos Final.ipynb` : modelos finais e comparações
	- `5 - Predição.ipynb` : realização de predições e validação
- `src/` : código fonte reutilizável e modular
	- `features/` : engenharia de features
		- `feature_engineering.py` : funções para transformar os dados
	- `forecast/` : módulo de predição
		- `recursive_forecast.py` : predições recursivas/encadeadas
	- `training/` : treinamento e avaliação
		- `model_evaluation.py` : métricas e avaliação de modelos
	- `validation/` : validação e processamento
		- `sample_generation.py` : geração de amostras para validação
- `tests/` : testes das funções de `src/features`
- `requirements.txt` : dependências do projeto
- `README.md` : este arquivo

**Dados**

- Fonte: arquivo CSV sintético em `data/raw/dataset_pronto_socorro.csv`.
- Observações: manter cópia dos dados brutos em `data/raw/` e versões limpas em `data/processed/`.

**Notebooks e fluxo recomendado**

1. **`1 - Análise Exploratória.ipynb`** : exploração inicial dos dados, colunas, valores faltantes e distribuições
2. **`2 - Modelo Linear.ipynb`** : baseline com modelos lineares
3. **`2.1 - Modelo Linear + Features.ipynb`** : engenharia de features e adição de novas variáveis
4. **`2.2 - Modelo Linear Refinado.ipynb`** : refinamentos e avaliação do modelo linear
5. **`3 - Modelos Regulares.ipynb`** : exploração de modelos com regularização (Ridge, Lasso, ElasticNet)
6. **`4 - Modelos Final.ipynb`** : modelos finais, ensembles e comparações entre abordagens
7. **`5 - Predição.ipynb`** : realização de predições, validação e análise de resultados

**Como reproduzir localmente**

Recomenda-se usar um ambiente virtual (venv ou conda). Exemplo com `venv` no PowerShell:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

Abrir o Jupyter Notebook:

```powershell
jupyter notebook
```

Rodar os testes:

```powershell
python -m unittest discover -s tests
```

**Código e módulos**

O código reutilizável está organizado em módulos temáticos em `src/`:

- **`src/features/feature_engineering.py`** : funções para engenharia de features e transformação dos dados
- **`src/forecast/recursive_forecast.py`** : módulo para realização de predições recursivas/encadeadas
- **`src/training/model_evaluation.py`** : funções para avaliação de modelos e cálculo de métricas
- **`src/validation/sample_generation.py`** : geração de amostras e estratégias de validação

Importe e use essas funções nos notebooks para manter o código limpo e reutilizável.

**Resultados e métricas**

Os números abaixo são os que os notebooks imprimem depois da correção das janelas móveis.

Baseline do notebook 2, holdout temporal de 20%, sem lags nem rolling:

| Modelo | MAE | RMSE | MAPE | R² |
|---|---|---|---|---|
| Regressão linear | 3.1658019959167865 | 3.929591882930698 | 18.95% | 0.24696353066566212 |

Notebook 2.1, mesmo holdout, com lags e rolling só com demanda passada:

| Modelo | MAE | RMSE | MAPE | R² |
|---|---|---|---|---|
| Regressão linear | 2.5385271739425845 | 3.18727751138531 | 15.00% | 0.5052589428920806 |

Notebook 4, média de `TimeSeriesSplit` com 10 folds:

| Modelo | MAE | RMSE | MAPE | R² |
|---|---|---|---|---|
| Ridge | 2.675824 | 3.346516 | 14.034958 | 0.429564 |
| Lasso | 2.664648 | 3.332411 | 14.083925 | 0.435551 |
| ElasticNet | 2.659857 | 3.325441 | 14.041307 | 0.437899 |
| LinearRegression | 2.676189 | 3.346987 | 14.036576 | 0.429383 |

O notebook 4 exporta o Ridge. No backtest operacional do notebook 5, últimos 14 dias completos (17 a 30/12/2024):

| Protocolo | MAE | RMSE | MAPE | R² |
|---|---|---|---|---|
| Plano da meia-noite (24h recursivas) | 2.7858076445201942 | 3.4988256828646445 | 13.03% | 0.33145897190738804 |
| Atualização horária (1 passo à frente) | 2.5789784535137508 | 3.2606482430110337 | 12.42% | 0.41938085339955655 |

**Limitações**

- Os dados são sintéticos e não representam um pronto-socorro real.
- As janelas móveis usam apenas a demanda anterior à hora prevista. Incluir a hora atual vazava o alvo e produzia erro quase zero.
- A previsão de 14 dias puramente recursiva, sem atualizar com demanda realizada, teve MAE 3.994652996990113 e R² -0.2676883569996489 no notebook 5.
- O uso pretendido é outro: após a hora 23:00, prever as próximas 24 horas e, a cada hora, atualizar a previsão seguinte com o valor observado.
- O ElasticNet ficou ligeiramente à frente na validação cruzada do notebook 4; o artefato salvo continua sendo o Ridge.

**Próximos passos sugeridos**

- Adicionar scripts de pré-processamento em `src/` para pipeline reproducível
- Explorar modelos não-lineares (tree-based, ensembles)

**Contribuição**

Contribuições e sugestões são bem-vindas. Abra uma issue descrevendo a proposta ou um pull request com mudanças.
