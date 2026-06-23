# `Análise de Qualidade com Python`

> Sistema de análise estatística de processos produtivos com ferramentas do Lean Six Sigma implementadas em Python.

---

## `Tecnologias`

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.x-darkblue)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![Six Sigma](https://img.shields.io/badge/Lean%20Six%20Sigma-Yellow%20Belt-yellow)

---

## `Objetivo`

Identificar padrões, outliers e instabilidades em processos de produção usando análise exploratória de dados e controle estatístico de processo (CEP).

---

## `Ferramentas Implementadas`

| `Ferramenta` | `Descrição` | `Arquivo` |
|---|---|---|
| EDA | Análise exploratória completa com estatística descritiva | `src/analise.py` |
| Diagrama de Pareto | Identificação dos produtos com mais defeitos (regra 80/20) | `src/graficos.py` |
| Histograma | Distribuição de defeitos com análise de assimetria | `src/graficos.py` |
| Boxplot + IQR | Detecção de outliers por intervalo interquartil | `src/outliers.py` |
| Gráfico de Controle (CEP) | Monitoramento de processo com limites UCL e LCL | `src/controle.py` |

---

## `Resultados`

- **`Produto B`** concentra ~59% de todos os defeitos → prioridade de intervenção
- **`Skewness de 1.17`** → processo com alta variabilidade e cauda assimétrica à direita
- **`UCL: 22.59 | LCL: -12.06`** → corredor de controle com desvio padrão elevado (5.8)
- Nenhum outlier pelo método IQR, mas oscilações significativas nos dias 6 e 12

---

## `Como Rodar`

```bash
# Clonar o repositório
git clone https://github.com/seu-usuario/analise_qualidade.git
cd analise_qualidade

# Criar ambiente virtual
python -m venv .venv
.venv\Scripts\activate

# Instalar dependências
pip install pandas matplotlib seaborn

# Executar análises
python src/analise.py
python src/graficos.py
python src/outliers.py
python src/controle.py
```

---
