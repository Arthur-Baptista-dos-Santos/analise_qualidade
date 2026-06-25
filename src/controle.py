import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho: str = "dados/vendas.csv") -> pd.DataFrame:
    return pd.read_csv(caminho)


def calcular_limites(df: pd.DataFrame) -> tuple[float, float, float]:
    media = df["defeitos"].mean()
    desvio = df["defeitos"].std()
    lcl = media - 3 * desvio
    ucl = media + 3 * desvio
    print(f"Média: {media:.2f} | LCL: {lcl:.2f} | UCL: {ucl:.2f}")
    return media, lcl, ucl


def grafico_controle(df: pd.DataFrame, media: float, lcl: float, ucl: float) -> None:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df["defeitos"].values, marker="o", color="steelblue", label="Defeitos")
    ax.axhline(media, color="green", linestyle="-", label=f"Média: {media:.2f}")
    ax.axhline(ucl, color="red", linestyle="--", label=f"UCL: {ucl:.2f}")
    ax.axhline(lcl, color="red", linestyle="--", label=f"LCL: {lcl:.2f}")
    ax.set_xlabel("Dia")
    ax.set_ylabel("Defeitos")
    ax.set_title("Gráfico de Controle - Defeitos por Dia (CEP)")
    ax.legend()

    plt.tight_layout()
    plt.savefig("dados/controle.png")
    plt.show()
    print("Gráfico de controle salvo em dados/controle.png")


def main() -> None:
    df = carregar_dados()
    media, lcl, ucl = calcular_limites(df)
    grafico_controle(df, media, lcl, ucl)


if __name__ == "__main__":
    main()
