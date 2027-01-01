# Base de dados — `fato_vendas.csv`

Os scripts deste projeto leem um arquivo local chamado `fato_vendas.csv`, que **não é versionado** neste repositório (cerca de 20 MB). Ele é derivado do dataset público brasileiro de e-commerce da Olist, considerando apenas itens de pedidos com status **entregue** (`order_status = "delivered"`).

Fonte pública dos dados: Brazilian E-Commerce Public Dataset by Olist (Kaggle) — https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Licença do dataset: **CC BY-NC-SA 4.0** (atribuição, uso não comercial, compartilhamento pela mesma licença). Os dados são reais, anonimizados pela Olist; os identificadores são hashes, sem nomes nem documentos.

## Como gerar

A partir das tabelas públicas da Olist, monte uma linha por item de pedido entregue:

- `olist_orders_dataset`: filtre `order_status = "delivered"`; `data_compra` é a data (AAAA-MM-DD) de `order_purchase_timestamp`.
- `olist_order_items_dataset`: itens do pedido (`order_item_id`, `product_id`, `seller_id`, `price` → `preco`, `freight_value` → `frete`), ligados por `order_id`.
- `olist_customers_dataset`: `customer_unique_id`, `customer_city` → `cidade` e `customer_state` → `estado`, ligados por `customer_id`.
- `olist_products_dataset`: `product_category_name` → `categoria`, ligado por `product_id`; categoria ausente na fonte é preenchida como `sem_categoria` (1.537 itens, R$ 170.726,63 na base usada).

Salve como `fato_vendas.csv` na mesma pasta do script, em UTF-8 (com ou sem BOM; o script lê com `encoding="utf-8-sig"`).

| Coluna | Conteúdo |
|---|---|
| `order_id` | Identificador do pedido |
| `order_item_id` | Número do item dentro do pedido |
| `data_compra` | Data da compra (AAAA-MM-DD) |
| `customer_unique_id` | Identificador único do cliente |
| `cidade` | Cidade do cliente |
| `estado` | UF do cliente |
| `product_id` | Identificador do produto |
| `categoria` | Categoria do produto |
| `seller_id` | Identificador do vendedor |
| `preco` | Preço do item, sem frete (R$) |
| `frete` | Valor do frete do item (R$) |

## Validação da base usada nos resultados

- 110.197 itens de pedidos entregues
- 96.478 pedidos únicos
- 93.358 clientes únicos
- Faturamento sem frete: R$ 13.221.498,11
- Ticket médio por pedido: R$ 137,04
- Período das compras: 15/09/2016 a 29/08/2018. Atenção à cobertura: set/2016 tem 1 pedido, nov/2016 nenhum pedido entregue e dez/2016 apenas 1 pedido; ago/2018 vai até o dia 29. Os primeiros meses não são comparáveis aos demais.

Se a sua base gerada tiver esses totais, os scripts reproduzem os gráficos e resumos publicados aqui.
