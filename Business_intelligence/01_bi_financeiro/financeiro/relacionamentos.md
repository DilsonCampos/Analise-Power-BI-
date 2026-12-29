# Relacionamentos e Cardinalidades — MER Financeiro

Abaixo estão os principais relacionamentos e cardinalidades (notação `1:1`, `1:N`, `N:N`) entre as entidades de um Modelo Entidade-Relacionamento (MER) financeiro, divididos por contexto.

## Diagrama Entidade-Relacionamento (Mermaid)

```mermaid
erDiagram
    PLANO_DE_CONTAS ||--o{ PLANO_DE_CONTAS : "conta pai"
    CENTRO_DE_CUSTO ||--o{ CENTRO_DE_CUSTO : "departamento pai"

    PARCEIRO ||--o{ TITULO : "possui"
    DOCUMENTO_FISCAL ||--o{ TITULO : "gera"

    TITULO ||--o{ RATEIO_PLANO_CONTAS : "rateado em"
    PLANO_DE_CONTAS ||--o{ RATEIO_PLANO_CONTAS : "classifica"

    TITULO ||--o{ RATEIO_CENTRO_CUSTO : "rateado em"
    CENTRO_DE_CUSTO ||--o{ RATEIO_CENTRO_CUSTO : "aloca"

    TITULO ||--o{ BAIXA : "recebe"
    CONTA_FINANCEIRA ||--o{ BAIXA : "movimenta"
    FORMA_DE_PAGAMENTO ||--o{ BAIXA : "utiliza"

    CONTA_FINANCEIRA ||--o{ MOVIMENTACAO_BANCARIA : "registra extrato"
    MOVIMENTACAO_BANCARIA ||--o{ CONCILIACAO : "concilia"
    BAIXA ||--o{ CONCILIACAO : "vincula"

    PLANO_DE_CONTAS ||--o{ ORCAMENTO : "previsto em"
    CENTRO_DE_CUSTO ||--o{ ORCAMENTO : "previsto em"
```

## 1. Hierarquias e Cadastros

* **Plano de Contas → Plano de Contas (`1:N`, auto-relacionamento):** Uma conta pai (ex.: *Despesas Operacionais*) pode ter várias contas filhas (ex.: *Aluguel*, *Energia*), mas cada conta filha tem apenas uma conta pai.

* **Centro de Custo → Centro de Custo (`1:N`, auto-relacionamento):** Mesma lógica caso você trabalhe com árvore de departamentos ou projetos (ex.: *Diretoria* → *TI*).

## 2. Origem e Obrigação (Contas a Pagar / Receber)

* **Parceiro → Título (`1:N`):** Um cliente ou fornecedor pode ter vários títulos ao longo do tempo; cada título pertence a um único parceiro.

* **Documento Fiscal → Título (`1:N`):** Uma única Nota Fiscal pode gerar vários títulos (ex.: faturamento em 30/60/90 dias). Se você usar a entidade `Parcela`, o vínculo costuma ser **Documento Fiscal → Título (`1:1` ou `1:N`)** e **Título → Parcela (`1:N`)**.

* **Título ↔ Plano de Contas (`N:N`):** Um título pode ser dividido entre várias categorias (ex.: uma fatura de serviços que engloba *Internet* e *Telefonia*), e uma categoria aparece em vários títulos. Resolve-se com uma tabela associativa **`Rateio_Plano_Contas`** (guardando o percentual ou valor).

* **Título ↔ Centro de Custo (`N:N`):** Da mesma forma, uma conta de energia pode ser rateada entre *Marketing* (30%), *TI* (50%) e *Vendas* (20%). Resolve-se com a tabela associativa **`Rateio_Centro_Custo`**.

> **Nota de simplificação:** Se o seu sistema não precisar de rateio, **Plano de Contas → Título** e **Centro de Custo → Título** podem ser apenas **`1:N`** direto (chave estrangeira na tabela `Titulo`).

## 3. Liquidação e Caixa (Baixas)

* **Título → Baixa (`1:N`):** Um título pode receber várias baixas (ex.: pagamento parcial de R$ 400 hoje e R$ 600 na semana que vem). Cada baixa pertence a um único título.

* **Conta Financeira → Baixa (`1:N`):** Uma conta bancária ou caixa físico registra várias baixas; cada baixa movimenta uma única conta financeira.

* **Forma de Pagamento → Baixa (`1:N`):** Uma forma de pagamento (ex.: *Pix*) é usada em várias baixas. *(Se o cliente pagar parte em dinheiro e parte no cartão, são duas baixas distintas vinculadas ao mesmo título.)*

## 4. Conciliação e Planejamento

* **Conta Financeira → Movimentação Bancária (`1:N`):** Uma conta tem várias linhas no extrato bancário; cada linha pertence a uma única conta.

* **Movimentação Bancária ↔ Baixa (`N:N` ou `1:N`):** Na prática bancária, o ideal é modelar como **`N:N`** (via tabela **`Conciliacao`**), pois:

  * Um pagamento em lote (1 linha no extrato) pode quitar vários títulos/baixas (`1:N`).

  * Raramente, uma baixa pode corresponder a mais de uma linha de extrato (ex.: valor + taxa destacada).

* **Plano de Contas + Centro de Custo → Orçamento (`1:N`):** Cada categoria e centro de custo pode ter vários registros de orçamento (um por mês/ano).

## Resumo das Cardinalidades

| Entidade A | Cardinalidade | Entidade B | Observação / Tabela Associativa | 
| ----- | ----- | ----- | ----- | 
| **Parceiro** | `1:N` | **Título** | Um parceiro tem vários títulos | 
| **Documento Fiscal** | `1:N` | **Título** | Uma NF pode gerar vários vencimentos | 
| **Título** | `1:N` | **Baixa** | Permite pagamentos parciais | 
| **Conta Financeira** | `1:N` | **Baixa** | Origem/destino efetivo do dinheiro | 
| **Forma de Pagamento** | `1:N` | **Baixa** | Meio usado na liquidação | 
| **Título** | `N:N` | **Centro de Custo** | Via **`Rateio_Centro_Custo`** (ou `N:1` sem rateio) | 
| **Título** | `N:N` | **Plano de Contas** | Via **`Rateio_Plano_Contas`** (ou `N:1` sem rateio) | 
| **Movimentação Bancária** | `N:N` | **Baixa** | Via **`Conciliacao`** (suporta pagamentos em lote) | 