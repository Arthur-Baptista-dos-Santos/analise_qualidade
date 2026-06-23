import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dados/vendas.csv")

media = df["defeitos"].mean()
desvio = df["defeitos"].std()

lcl = media - 3 * desvio
ucl = media + 3 * desvio

print(f"Média: {media:.2f}")
print(f"LCL (Limite inferior): {lcl:.2f}")
print(f"UCL (Limite superior): {ucl:.2f}")

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(df["defeitos"].values, marker="o", color="steelblue", label="Defeitos") # type: ignore
ax.axhline(media, color="green", linestyle="-", label=f"Média: {media:.2f}")
ax.axhline(ucl, color="red", linestyle="--", label=f"UCL: {ucl:.2f}")
ax.axhline(lcl, color="red", linestyle="--", label=f"LCL: {lcl:.2f}")

ax.set_xlabel("Dia")
ax.set_ylabel("Defeitos")
ax.set_title("Gráfico de Controle — Defeitos por Dia")
ax.legend()

plt.tight_layout()
plt.savefig("dados/controle.png")
plt.show()
