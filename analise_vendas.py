"""Projeto 1 — Análise exploratória de vendas de e-commerce (dataset público Olist).
Autor: José Eduardo Candal Carvalho
Ferramentas: Python, Pandas, Matplotlib.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter, NullFormatter, NullLocator

PASTA = Path(__file__).resolve().parent
df = pd.read_csv(PASTA / "fato_vendas.csv", parse_dates=["data_compra"], encoding="utf-8-sig")

# Validação básica da base (ver DADOS.md)
colunas = ["order_id", "order_item_id", "data_compra", "customer_unique_id",
           "cidade", "estado", "product_id", "categoria", "seller_id",
           "preco", "frete"]
assert list(df.columns) == colunas, "esquema diferente do DADOS.md"
assert df[colunas].notna().all().all(), "há valores nulos na base"
assert (df["preco"] > 0).all() and (df["frete"] >= 0).all()
assert not df.duplicated(["order_id", "order_item_id"]).any()

print(f"Itens de pedidos entregues: {len(df):,}".replace(",", "."))
print(f"Pedidos únicos: {df['order_id'].nunique():,}".replace(",", "."))
def reais(v):  # formatação pt-BR: 13.221.498,11
    return f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

print(f"Faturamento (sem frete): R$ {reais(df['preco'].sum())}")
pedidos = df.groupby("order_id")["preco"].sum()
print(f"Ticket médio por pedido: R$ {reais(pedidos.mean())}")

def _eixo_reais(v, _):
    if abs(v) >= 1_000_000:
        return f"R$ {v/1_000_000:.1f} mi".replace(".", ",")
    return f"R$ {v/1000:,.0f} mil".replace(",", ".")
reais_mil = FuncFormatter(_eixo_reais)

# Evolução mensal do faturamento (meses sem pedidos aparecem com zero)
mensal = df.groupby(df["data_compra"].dt.to_period("M"))["preco"].sum()
mensal.index = mensal.index.to_timestamp()
mensal = mensal.reindex(pd.date_range(mensal.index.min(), mensal.index.max(), freq="MS"), fill_value=0)
fig, ax = plt.subplots(figsize=(10, 4))
mensal.plot(ax=ax, marker="o", linewidth=2)
ax.set_title("Faturamento mensal — e-commerce Olist (pedidos entregues)")
ax.set_xlabel("Mês da compra"); ax.set_ylabel("Faturamento")
ax.yaxis.set_major_formatter(reais_mil); ax.grid(alpha=.3)
meses = ["jan", "fev", "mar", "abr", "mai", "jun",
         "jul", "ago", "set", "out", "nov", "dez"]
ticks = mensal.index[::3]
ax.set_xticks(ticks)
ax.set_xticklabels([f"{meses[d.month - 1]}/{d.year % 100:02d}" for d in ticks])
ax.xaxis.set_minor_locator(NullLocator())
ax.xaxis.set_minor_formatter(NullFormatter())
fig.tight_layout(); fig.savefig(PASTA / "faturamento_mensal.png", dpi=150)

# Top 10 categorias e estados
for coluna, rotulo, titulo, arquivo in [
    ("categoria", "Categoria", "Top 10 categorias por faturamento", "top_categorias.png"),
    ("estado", "Estado (UF)", "Top 10 estados por faturamento", "top_estados.png"),
]:
    top = df.groupby(coluna)["preco"].sum().nlargest(10).sort_values()
    if coluna == "categoria":  # rótulo legível: beleza_saude -> beleza saude
        top.index = [c.replace("_", " ") for c in top.index]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    top.plot.barh(ax=ax)
    ax.set_title(titulo); ax.set_xlabel("Faturamento"); ax.set_ylabel(rotulo)
    ax.xaxis.set_major_formatter(reais_mil); ax.grid(axis="x", alpha=.3)
    fig.tight_layout(); fig.savefig(PASTA / arquivo, dpi=150)
    print(f"\n{titulo}:")
    for nome, valor in top.sort_values(ascending=False).items():
        print(f"  {nome}: R$ {reais(valor)}")
