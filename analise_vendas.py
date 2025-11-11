# ===========================================================
# Projeto: Análise de Vendas - Constance Calçados
# Autor: Issac Alves Gomes De Almeida
# ===========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. Leitura dos dados
# ==============================
# Corrigido: nome da coluna é "Data" e não "data_venda"
df = pd.read_csv("dados/vendas.csv", parse_dates=["Data"])

# Criar coluna de total da venda
df["Total"] = df["Quantidade"] * df["Preco_Unitario"]

print("✅ Dados carregados com sucesso!")
print(df.head(), "\n")

# ==============================
# 2. Estatísticas básicas
# ==============================
print("=== Estatísticas Gerais ===")
print(df.describe(), "\n")

# Faturamento total
faturamento_total = df["Total"].sum()
print(f"💰 Faturamento Total: R$ {faturamento_total:,.2f}")

# Produto mais vendido
produto_mais_vendido = df.groupby("Produto")["Quantidade"].sum().idxmax()
print(f"🏆 Produto mais vendido: {produto_mais_vendido}")

# ==============================
# 3. Análise temporal
# ==============================
# Criar coluna de mês (corrigido para usar 'Data')
df["Mes"] = df["Data"].dt.to_period("M")

# Vendas por mês
vendas_mensais = df.groupby("Mes")["Total"].sum().reset_index()

# Gráfico de linha – Faturamento mensal
plt.figure(figsize=(8, 5))
plt.plot(vendas_mensais["Mes"].astype(str), vendas_mensais["Total"], marker="o", color="royalblue")
plt.title("📈 Faturamento Mensal - Constance Calçados")
plt.xlabel("Mês")
plt.ylabel("Faturamento (R$)")
plt.grid(True)
plt.tight_layout()
plt.show()

# ==============================
# 4. Top produtos por faturamento
# ==============================
top_produtos = df.groupby("Produto")["Total"].sum().sort_values(ascending=False)

# Gráfico de barras – Top produtos
plt.figure(figsize=(8, 5))
top_produtos.plot(kind="bar", color="mediumseagreen")
plt.title("🏆 Top Produtos por Faturamento")
plt.ylabel("Faturamento (R$)")
plt.tight_layout()
plt.show()

# ==============================
# 5. Conclusões
# ==============================
mes_top = vendas_mensais.loc[vendas_mensais["Total"].idxmax(), "Mes"]

print("\n=== Conclusões ===")
print(f"- O produto mais vendido foi: {produto_mais_vendido}")
print(f"- O mês com maior faturamento foi: {mes_top}")
print("- As análises mostram tendências de compra que podem guiar promoções e estoque.")
