import pandas as pd

df = pd.read_csv("dados/vendas.csv")

print (df.head())
print ("\n")
print (df.info())
print ("\n")
print (df.describe())

print("\n--- Análise por Produto ---")
print(df.groupby("produto")["defeitos"].sum().sort_values(ascending=False))

print("\n--- Média de vendas por categoria ---")
print(df.groupby("categoria")["vendas"].mean())
