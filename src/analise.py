import pandas as pd


def carregar_dados(caminho: str = "dados/vendas.csv") -> pd.DataFrame:
    return pd.read_csv(caminho)


def resumo_geral(df: pd.DataFrame) -> None:
    print("=== Primeiras linhas ===")
    print(df.head())
    print("\n=== Tipos e valores nulos ===")
    print(df.info())
    print("\n=== Estatísticas descritivas ===")
    print(df.describe())


def analise_por_produto(df: pd.DataFrame) -> None:
    print("\n=== Defeitos por Produto ===")
    print(df.groupby("produto")["defeitos"].sum().sort_values(ascending=False))


def media_vendas_por_categoria(df: pd.DataFrame) -> None:
    print("\n=== Média de Vendas por Categoria ===")
    print(df.groupby("categoria")["vendas"].mean())


def main() -> None:
    df = carregar_dados()
    resumo_geral(df)
    analise_por_produto(df)
    media_vendas_por_categoria(df)


if __name__ == "__main__":
    main()
