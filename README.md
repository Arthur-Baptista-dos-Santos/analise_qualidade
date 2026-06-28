# `Análise de Qualidade com Python`

> Sistema de análise estatística de processos produtivos com ferramentas do Lean Six Sigma implementadas em Python.

---

## `Tecnologias`

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.x-darkblue)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12-teal)
![Six Sigma](https://img.shields.io/badge/Lean%20Six%20Sigma-Yellow%20Belt-yellow)
![License](https://img.shields.io/badge/license-MIT-green)

---

## `O que faz`

Analisa dados de defeitos de produção usando estatística descritiva e controle estatístico de processo (CEP). Identifica produtos problemáticos, detecta outliers e monitora a estabilidade do processo com ferramentas do Lean Six Sigma.

---

## `Ferramentas implementadas`

| `Ferramenta` | `Descrição` | `Arquivo` |
|---|---|---|
| EDA | Análise exploratória com estatística descritiva completa | `src/analise.py` |
| Diagrama de Pareto | Identifica os produtos com mais defeitos (regra 80/20) | `src/graficos.py` |
| Histograma | Distribuição de defeitos com análise de assimetria (skewness) | `src/graficos.py` |
| Boxplot + IQR | Detecção de outliers por intervalo interquartil | `src/outliers.py` |
| Gráfico de Controle (CEP) | Monitoramento do processo com limites UCL e LCL (3σ) | `src/controle.py` |

---

## `Resultados`

- **`Produto B`** concentra ~59% de todos os defeitos → prioridade de intervenção
- **`Skewness: 1.17`** → processo com alta variabilidade e cauda assimétrica à direita
- **`UCL: 22.59 | LCL: -12.06`** → corredor de controle com desvio padrão elevado (5.8)
- Nenhum outlier pelo método IQR, mas oscilações significativas nos dias 6 e 12

---

## `Pré-requisitos`

- Python 3.10+

---

## `Instalação`

```bash
git clone https://github.com/Arthur-Baptista-dos-Santos/analise_qualidade.git
cd analise_qualidade

python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

---

## `Uso`

Cada script é independente e pode ser executado separadamente:

```bash
python src/analise.py    # EDA e estatísticas descritivas
python src/graficos.py   # Pareto e histograma
python src/outliers.py   # Detecção de outliers com boxplot
python src/controle.py   # Gráfico de controle CEP
```

Os gráficos são salvos automaticamente em `dados/`.

---

## `Estrutura`

```
analise_qualidade/
├── dados/
│   ├── vendas.csv        # dataset de produção
│   ├── pareto.png        # output gerado localmente
│   ├── histograma.png    # output gerado localmente
│   ├── boxplot.png       # output gerado localmente
│   └── controle.png      # output gerado localmente
├── docs/
│   └── screenshots/      # gráficos versionados para documentação
├── src/
│   ├── analise.py        # EDA e estatísticas descritivas
│   ├── graficos.py       # Pareto e histograma
│   ├── outliers.py       # detecção de outliers IQR
│   └── controle.py       # gráfico de controle CEP
├── .gitignore
├── requirements.txt
└── README.md
```

---

## `Conceitos aplicados`

- **`EDA`**: análise exploratória para entender distribuição, tendência central e dispersão dos dados
- **`Diagrama de Pareto`**: (regra 80/20) 80% dos defeitos concentrados em 20% dos produtos
- **`Skewness`**: (assimetria da distribuição) indica se os defeitos se concentram acima ou abaixo da média
- **`IQR`**: (intervalo interquartil) método robusto para detectar outliers sem assumir distribuição normal
- **`CEP`**: (controle estatístico de processo) monitora se o processo está dentro dos limites de 3 desvios padrão (UCL/LCL)
- **`Lean Six Sigma`**: metodologia de melhoria de processos que guia as análises implementadas

---

## `Demonstração`

**Diagrama de Pareto** — Produto B concentra ~59% dos defeitos, confirmando a regra 80/20 do Lean Six Sigma.

![Diagrama de Pareto](docs/screenshots/pareto.png)

---

**Histograma de Defeitos** — Distribuição assimétrica à direita (skewness 1.17): média 5.3 vs mediana 3.0 indicam cauda longa com dias de alta ocorrência.

![Histograma de Defeitos](docs/screenshots/histograma.png)

---

**Boxplot com Limites IQR** — Limite superior IQR em 19.75; nenhum outlier identificado pelo método, mas variabilidade elevada (IQR amplo).

![Boxplot IQR](docs/screenshots/boxplot.png)

---

**Gráfico de Controle CEP** — Processo dentro dos limites UCL/LCL, mas pico no dia 12 (18 defeitos) sinaliza causa especial a investigar.

![Gráfico de Controle CEP](docs/screenshots/controle.png)

---

## `Licença`

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE) para mais informações.

---

## `Autor`

**Arthur Baptista dos Santos**
RM 565346 — Inteligência Artificial · FIAP 2025–2026

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Arthur%20Baptista-0077B5?logo=linkedin)](https://linkedin.com/in/arthur-baptista-dos-santos)
[![GitHub](https://img.shields.io/badge/GitHub-Arthur--Baptista--dos--Santos-181717?logo=github)](https://github.com/Arthur-Baptista-dos-Santos)
