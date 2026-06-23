import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dados/vendas.csv")

Q1 = df["defeitos"].quantile(0.25)
Q3 = df["defeitos"].quantile(0.75)
IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

outliers = df[(df["defeitos"] < limite_inferior) | (df["defeitos"] > limite_superior)]

print(f"Q1: {Q1} | Q3: {Q3} | IQR: {IQR}")
print(f"Limite inferior: {limite_inferior} | Limite superior: {limite_superior}")
print(f"\nOutliers encontrados:")
print(outliers[["data", "produto", "defeitos"]])

fig, ax = plt.subplots(figsize=(8, 5))

ax.boxplot(df["defeitos"], vert=True)
ax.axhline(limite_superior, color="red", linestyle="--", label=f"Limite superior: {limite_superior}")
ax.axhline(limite_inferior, color="blue", linestyle="--", label=f"Limite inferior: {limite_inferior:.2f}")

ax.set_ylabel("Defeitos")
ax.set_title("Boxplot de Defeitos com Limites IQR")
ax.legend()

plt.tight_layout()
plt.savefig("dados/boxplot.png")
plt.show()
