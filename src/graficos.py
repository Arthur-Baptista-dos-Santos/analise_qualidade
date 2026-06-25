import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho: str = "dados/vendas.csv") -> pd.DataFrame:
    return pd.read_csv(caminho)


def grafico_pareto(df: pd.DataFrame) -> None:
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

    plt.title("Diagrama de Pareto — Defeitos por Produto")
    plt.tight_layout()
    plt.savefig("dados/pareto.png")
    plt.show()
    print("Pareto salvo em dados/pareto.png")


def grafico_histograma(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["defeitos"], bins=6, color="steelblue", edgecolor="black")
    ax.axvline(df["defeitos"].mean(), color="red", linestyle="--",
               label=f'Média: {df["defeitos"].mean():.1f}')
    ax.axvline(df["defeitos"].median(), color="orange", linestyle="--",
               label=f'Mediana: {df["defeitos"].median():.1f}')
    ax.set_xlabel("Quantidade de Defeitos")
    ax.set_ylabel("Frequência")
    ax.set_title("Distribuição de Defeitos")
    ax.legend()

    plt.tight_layout()
    plt.savefig("dados/histograma.png")
    plt.show()

    skew = df["defeitos"].skew()
    print(f"Assimetria (skewness): {skew:.2f}")
    print("Skewness > 0 → cauda à direita (concentração de defeitos acima da média)")
    print("Histograma salvo em dados/histograma.png")


def main() -> None:
    df = carregar_dados()
    grafico_pareto(df)
    grafico_histograma(df)


if __name__ == "__main__":
    main()
