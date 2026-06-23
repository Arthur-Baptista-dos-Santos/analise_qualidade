import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dados/vendas.csv")


# Gráfico de Pareto - defeitos por produto
defeitos = df.groupby("produto")["defeitos"].sum().sort_values(ascending=False)
acumulado = defeitos.cumsum() / defeitos.sum() * 100

fig, ax1 = plt.subplots(figsize=(8, 5))

ax1.bar(defeitos.index, defeitos.values, color="steelblue")
ax1.set_ylabel("Total de Defeitos")
ax1.set_xlabel("Produto")

ax2 = ax1.twinx()
ax2.plot(defeitos.index, acumulado.values, color="red", marker="o")
ax2.set_ylabel("Acumulado %")
ax2.axhline(80, color="gray", linestyle="--")

plt.title("Diagrama de Pareto - Defeitos por Produto")
plt.tight_layout()
plt.savefig("dados/pareto.png")


# Histograma de defeitos
fig, ax = plt.subplots(figsize=(8, 5))

ax.hist(df["defeitos"], bins=6, color="steelblue", edgecolor="black")
ax.axvline(df["defeitos"].mean(), color="red", linestyle="--", label=f'Média: {df["defeitos"].mean():.1f}')
ax.axvline(df["defeitos"].median(), color="orange", linestyle="--", label=f'Mediana: {df["defeitos"].median():.1f}')

ax.set_xlabel("Quantidade de Defeitos")
ax.set_ylabel("Frequência")
ax.set_title("Distribuição de Defeitos")
ax.legend()

plt.tight_layout()
plt.savefig("dados/histograma.png")
print(f"Assimetria (skewness): {df['defeitos'].skew():.2f}")
print("Skewness > 0 = cauda à direita (outliers altos)")
print("Skewness próximo de 0 = distribuição simétrica (processo estável)")
plt.show()
