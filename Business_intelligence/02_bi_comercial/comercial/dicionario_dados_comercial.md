# 📘 Dicionário de Dados | BI Comercial

**Projeto:** Business Intelligence com Power BI  
**Módulo:** `02_bi_comercial`  
**Versão:** 1.0  
**Status:** Modelo proposto, baseado no script `tabelas_comercial.py`

> Tipos descritos conforme o SQLite. `TEXT` para datas não garante automaticamente um formato válido. Dados reais e regras operacionais ainda precisam ser validados.

## 1. Objetivo

Registrar a definição de todas as tabelas e campos do banco comercial normalizado, facilitando manutenção, testes, rastreabilidade e futura modelagem dimensional no Power BI.

## 2. Inventário de tabelas

| Tabela | Finalidade |
|---|---|
| `cliente` | Cadastro dos compradores |
| `vendedor` | Responsáveis comerciais |
| `categoria_produto` | Categorias de produtos |
| `produto` | Catálogo de produtos |
| `pedido` | Cabeçalho da venda |
| `item_pedido` | Itens e valores negociados |
| `forma_pagamento` | Modalidades de pagamento |
| `pagamento_pedido` | Recebimentos por pedido |

## 3. Definição dos campos

### 3.1 `cliente`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_cliente` | `INTEGER` | PK | Identificador do cliente |
| `nome_cliente` | `TEXT` | NOT NULL | Nome ou razão social |
| `tipo_pessoa` | `TEXT` | NOT NULL; F/J | Pessoa física ou jurídica |
| `documento` | `TEXT` | UNIQUE; opcional | Documento cadastral |
| `ativo` | `INTEGER` | DEFAULT 1; 0/1 | Situação do cadastro |

### 3.2 `vendedor`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_vendedor` | `INTEGER` | PK | Identificador do vendedor |
| `nome_vendedor` | `TEXT` | NOT NULL | Nome do vendedor |
| `ativo` | `INTEGER` | DEFAULT 1; 0/1 | Situação do cadastro |

### 3.3 `categoria_produto`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_categoria` | `INTEGER` | PK | Identificador da categoria |
| `nome_categoria` | `TEXT` | NOT NULL; UNIQUE | Nome da categoria |

### 3.4 `produto`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_produto` | `INTEGER` | PK | Identificador do produto |
| `id_categoria` | `INTEGER` | FK; NOT NULL | Categoria do produto |
| `descricao_produto` | `TEXT` | NOT NULL | Descrição do produto |
| `sku` | `TEXT` | UNIQUE; opcional | Código comercial |
| `ativo` | `INTEGER` | DEFAULT 1; 0/1 | Situação do cadastro |

### 3.5 `pedido`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_pedido` | `INTEGER` | PK | Identificador do pedido |
| `id_cliente` | `INTEGER` | FK; NOT NULL | Cliente responsável |
| `id_vendedor` | `INTEGER` | FK; opcional | Vendedor associado |
| `data_pedido` | `TEXT` | NOT NULL | Data do pedido, sugerido ISO 8601 |
| `status_pedido` | `TEXT` | NOT NULL; domínio | ABERTO, FATURADO ou CANCELADO |

### 3.6 `item_pedido`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_pedido` | `INTEGER` | PK composta; FK | Pedido do item |
| `numero_item` | `INTEGER` | PK composta; > 0 | Sequência do item no pedido |
| `id_produto` | `INTEGER` | FK; NOT NULL | Produto comercializado |
| `quantidade` | `NUMERIC` | NOT NULL; > 0 | Quantidade vendida |
| `preco_unitario` | `NUMERIC` | NOT NULL; >= 0 | Preço unitário praticado |
| `desconto_valor` | `NUMERIC` | DEFAULT 0; >= 0 | Desconto monetário do item |

### 3.7 `forma_pagamento`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_forma_pagamento` | `INTEGER` | PK | Identificador da forma de pagamento |
| `descricao` | `TEXT` | NOT NULL; UNIQUE | Descrição da modalidade |

### 3.8 `pagamento_pedido`

| Campo | Tipo SQLite | Restrição / chave | Descrição |
|---|---|---|---|
| `id_pagamento` | `INTEGER` | PK | Identificador do pagamento |
| `id_pedido` | `INTEGER` | FK; NOT NULL | Pedido pago |
| `id_forma_pagamento` | `INTEGER` | FK; NOT NULL | Modalidade utilizada |
| `data_pagamento` | `TEXT` | NOT NULL | Data efetiva do pagamento, sugerido ISO 8601 |
| `valor_pago` | `NUMERIC` | NOT NULL; > 0 | Valor recebido |

## 4. Relacionamentos (FK)

| Tabela de origem | Campo | Tabela referenciada | Campo |
|---|---|---|---|
| `produto` | `id_categoria` | `categoria_produto` | `id_categoria` |
| `pedido` | `id_cliente` | `cliente` | `id_cliente` |
| `pedido` | `id_vendedor` | `vendedor` | `id_vendedor` |
| `item_pedido` | `id_pedido` | `pedido` | `id_pedido` |
| `item_pedido` | `id_produto` | `produto` | `id_produto` |
| `pagamento_pedido` | `id_pedido` | `pedido` | `id_pedido` |
| `pagamento_pedido` | `id_forma_pagamento` | `forma_pagamento` | `id_forma_pagamento` |

## 5. Regras e cálculos

- `item_pedido`: `quantidade > 0`, `preco_unitario >= 0` e `0 <= desconto_valor <= quantidade * preco_unitario`.
- `pagamento_pedido.valor_pago > 0`.
- `pedido.status_pedido` aceita `ABERTO`, `FATURADO` e `CANCELADO` nesta versão proposta.
- `cliente.tipo_pessoa` aceita `F` ou `J`.
- Campos `ativo` aceitam `0` ou `1`.
- **Valor bruto do item:** `quantidade * preco_unitario`.
- **Valor líquido preliminar:** `quantidade * preco_unitario - desconto_valor`. Impostos, frete e devoluções exigem regras adicionais.
- A soma dos pagamentos não deve ser usada como valor de venda sem conciliação.

## 6. Normalização e granularidade

- **1FN:** cada linha contém valores atômicos; produtos de um pedido são registrados separadamente.
- **2FN:** os atributos do item dependem da chave composta `(id_pedido, numero_item)`.
- **3FN:** dados de cliente, vendedor, categoria e forma de pagamento ficam em suas próprias tabelas.
- **Granularidade de `item_pedido`:** um item de pedido por linha.
- **Granularidade de `pagamento_pedido`:** um pagamento por linha.

## 7. Integração com Power BI

- Derivar `FATO_VENDAS` de `pedido` + `item_pedido`, com uma linha por item.
- Criar dimensões `DIM_CLIENTE`, `DIM_PRODUTO`, `DIM_VENDEDOR` e `DIM_DATA`.
- Modelar recebimentos separadamente para evitar duplicação ao combinar itens e pagamentos.
- Verificar integração com o BI Financeiro antes de manter pagamentos em dois módulos.

## 8. Segurança e qualidade

- [ ] Restringir acesso ao campo `documento` de clientes.
- [ ] Validar unicidade dos identificadores.
- [ ] Verificar FKs e registros órfãos.
- [ ] Padronizar datas no formato `AAAA-MM-DD`.
- [ ] Validar pedidos sem itens, devoluções e cancelamentos.
- [ ] Confirmar domínios e obrigatoriedades com o negócio.
- [ ] Revisar arredondamento e precisão monetária para produção.

## 9. Arquivos relacionados

- [Relacionamentos comerciais](relacionamentos.md)
- [Script de criação das tabelas](tabelas_comercial.py)

## 10. Histórico de versões

| Versão | Alteração |
|---|---|
| 1.0 | Criação do dicionário das oito tabelas comerciais |
