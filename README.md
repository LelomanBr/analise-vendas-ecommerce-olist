# Análise de Vendas de E-commerce — Olist

Projeto de análise de dados em Python sobre o dataset público brasileiro de e-commerce da Olist (pedidos entregues, compras de 15/09/2016 a 29/08/2018; cobertura inicial irregular — ver DADOS.md).

**Autor:** José Eduardo Candal Carvalho — Analista de Dados/BI
**Ferramentas:** Python, Pandas, Matplotlib

## O que o projeto faz
- Carrega e valida a base de itens de pedidos entregues (110.197 itens, 96.478 pedidos)
- Calcula faturamento total (R$ 13,22 milhões sem frete) e ticket médio por pedido (R$ 137,04)
- Gera a evolução mensal do faturamento (pico em nov/2017: R$ 987.765,37; meses iniciais com cobertura irregular)
- Identifica as 10 categorias e os 10 estados com maior faturamento

## Como executar
1. Gere o arquivo `fato_vendas.csv` a partir do dataset público da Olist, seguindo o esquema e os totais de validação em [`DADOS.md`](DADOS.md), e salve-o nesta pasta
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute: `python analise_vendas.py` (no Linux/macOS, `python3 analise_vendas.py`). Testado com Python 3.12, pandas 2.1 e 3.1, matplotlib 3.6 e 3.11

## Resultados
Os gráficos gerados são `faturamento_mensal.png`, `top_categorias.png` e `top_estados.png`.
