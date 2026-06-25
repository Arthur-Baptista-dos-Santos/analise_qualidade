import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho: str = "dados/vendas.csv") -> pd.DataFrame:
    return pd.read_csv(caminho)


def detectar_outliers(df: pd.DataFrame) -> pd.DataFrame:
    Q1 = df["defeitos"].quantile(0.25)
    Q3 = df["defeitos"].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    print(f"Q1: {Q1} | Q3: {Q3} | IQR: {IQR}")
    print(f"Limite inferior: {limite_inferior:.2f} | Limite superior: {limite_superior:.2f}")

    outliers = df[(df["defeitos"] < limite_inferior) | (df["defeitos"] > limite_superior)]
    print(f"\nOutliers encontrados: {len(outliers)}")
    if not outliers.empty:
        print(outliers[["data", "produto", "defeitos"]])

    return outliers, limite_inferior, limite_superior


def grafico_boxplot(df: pd.DataFrame, limite_inferior: float, limite_superior: float) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.boxplot(df["defeitos"], vert=True)
    ax.axhline(limite_superior, color="red", linestyle="--",
               label=f"Limite superior: {limite_superior:.2f}")
    ax.axhline(limite_inferior, color="blue", linestyle="--",
               label=f"Limite inferior: {limite_inferior:.2f}")
    ax.set_ylabel("Defeitos")
    ax.set_title("Boxplot de Defeitos com Limites IQR")
    ax.legend()

    plt.tight_layout()
    plt.savefig("dados/boxplot.png")
    plt.show()
    print("Boxplot salvo em dados/boxplot.png")


def main() -> None:
    df = carregar_dados()
    outliers, lim_inf, lim_sup = detectar_outliers(df)
    grafico_boxplot(df, lim_inf, lim_sup)


if __name__ == "__main__":
    main()
