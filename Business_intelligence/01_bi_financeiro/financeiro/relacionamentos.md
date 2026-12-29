# 📊 MER FINANCEIRO
## Modelo Entidade-Relacionamento Financeiro

**Projeto:** Business Intelligence com Power BI  
**Documento:** Modelagem de Dados Financeiros  
**Versão:** 1.1  
**Status:** Em desenvolvimento

---

## 1. Objetivo

Documentar as entidades, os relacionamentos e as regras
de negócio utilizadas na modelagem dos dados financeiros.

O modelo tem como finalidade apoiar análises de:

- Contas a pagar
- Contas a receber
- Receitas e despesas
- Fluxo de caixa
- Movimentações financeiras
- Resultados por parceiro
- Indicadores financeiros

---

## 2. Conceito de Parceiro

### 2.1 O que é um parceiro?

No contexto deste modelo financeiro, a entidade
`DIM_PARCEIRO` representa pessoas físicas ou jurídicas
que possuem algum relacionamento comercial ou
financeiro com a organização.

O termo **parceiro** é utilizado como uma classificação
abrangente, permitindo representar diferentes
participantes das operações financeiras.

> **Observação importante:**
> Parceiro não significa necessariamente sócio
> ou parceiro comercial estratégico.
>
> No modelo financeiro, pode representar qualquer
> pessoa ou organização associada a uma transação,
> conforme as regras do sistema de origem.

---

## 3. Classificação dos Parceiros

| Tipo de Parceiro | Descrição | Exemplo de Operação |
|---|---|---|
| Cliente | Pessoa ou empresa que compra produtos ou serviços | Contas a receber |
| Fornecedor | Pessoa ou empresa que fornece produtos | Contas a pagar |
| Prestador de serviços | Profissional ou empresa contratada | Pagamento de serviços |
| Transportadora | Empresa responsável pelo transporte | Pagamento de fretes |
| Colaborador | Funcionário com movimentações financeiras | Reembolsos e adiantamentos |
| Instituição financeira | Banco ou instituição de pagamento | Tarifas e operações bancárias |
| Outros | Participantes não classificados nas categorias anteriores | Operações diversas |

### 3.1 Observações

- Um parceiro pode ser pessoa física ou jurídica.
- Um parceiro pode desempenhar mais de uma função.
- Um cliente também pode ser fornecedor.
- A classificação depende das regras de negócio.
- Nem todo parceiro precisa possuir movimentações financeiras.
- Um lançamento pode não possuir parceiro identificado,
  dependendo das regras do sistema de origem.

---

## 4. Estrutura da DIM_PARCEIRO

### 4.1 Campos sugeridos

| Campo | Tipo de Dado | Descrição |
|---|---|---|
| ID_PARCEIRO | Inteiro ou texto | Identificador único do parceiro |
| NOME_PARCEIRO | Texto | Nome ou razão social |
| TIPO_PESSOA | Texto | Física ou jurídica |
| DOCUMENTO | Texto | CPF ou CNPJ, quando aplicável |
| TIPO_PARCEIRO | Texto | Classificação do parceiro |
| CIDADE | Texto | Cidade |
| UF | Texto | Unidade federativa |
| STATUS | Texto | Ativo ou inativo |
| DATA_CADASTRO | Data | Data de cadastro |

> **Nota de segurança:**
> CPF, CNPJ e outros dados pessoais devem ser
> tratados conforme as políticas de privacidade
> e proteção de dados aplicáveis.

---

## 5. Exemplo de Cadastro

| ID_PARCEIRO | NOME_PARCEIRO | TIPO_PARCEIRO |
|---|---|---|
| 001 | Empresa ABC | Cliente |
| 002 | Fornecedor XYZ | Fornecedor |
| 003 | Transportadora Alfa | Prestador de serviços |
| 004 | Banco Exemplo | Instituição financeira |

**Observação:** os registros apresentados são fictícios
e servem apenas para ilustrar a modelagem.

---

## 6. Relacionamento com a FATO_FINANCEIRO

A tabela `FATO_FINANCEIRO` registra os eventos
financeiros da organização.

A dimensão `DIM_PARCEIRO` permite identificar
os participantes relacionados a esses eventos.

### 6.1 Cardinalidade

Relacionamento proposto:

**DIM_PARCEIRO (1) → (N) FATO_FINANCEIRO**

Isso significa que:

- Um parceiro pode possuir vários lançamentos.
- Cada lançamento pode referenciar um parceiro.
- A identificação do parceiro depende das regras
  de preenchimento do sistema de origem.

### 6.2 Diagrama Mermaid

```mermaid
erDiagram
    DIM_PARCEIRO ||--o{ FATO_FINANCEIRO : participa

    DIM_PARCEIRO {
        int ID_PARCEIRO PK
        string NOME_PARCEIRO
        string TIPO_PESSOA
        string TIPO_PARCEIRO
        string STATUS
    }

    FATO_FINANCEIRO {
        int ID_LANCAMENTO PK
        int ID_PARCEIRO FK
        date DATA_LANCAMENTO
        string TIPO_MOVIMENTO
        decimal VALOR
    }
```

---

## 7. Exemplo de Movimentações Financeiras

| ID_LANCAMENTO | ID_PARCEIRO | TIPO_MOVIMENTO | VALOR |
|---|---|---|---|
| 1001 | 001 | Receita | 5000,00 |
| 1002 | 002 | Despesa | 2500,00 |
| 1003 | 003 | Despesa | 800,00 |

**Observação:** valores e registros fictícios.

---

## 8. Regras de Negócio

### RN001 - Identificação do Parceiro

Cada parceiro deverá possuir um identificador único
dentro da dimensão.

### RN002 - Classificação

Os parceiros deverão ser classificados conforme
as categorias definidas pela área financeira.

### RN003 - Múltiplas Funções

Um parceiro poderá atuar como cliente e fornecedor.

Caso seja necessário registrar múltiplas funções
simultaneamente, deverá ser avaliada uma estrutura
específica de classificação.

### RN004 - Integridade Referencial

Os identificadores de parceiros utilizados na tabela
fato deverão corresponder aos registros da dimensão.

### RN005 - Parceiros Não Identificados

Quando permitido pelo negócio, lançamentos sem
parceiro identificado poderão ser associados a um
registro técnico denominado:

**PARCEIRO NÃO INFORMADO**

Essa abordagem deverá ser validada antes da implementação.

### RN006 - Histórico

Alterações cadastrais relevantes deverão ser avaliadas
para determinar a necessidade de manter histórico.

---

## 9. Cuidados na Modelagem

### 9.1 Parceiro com múltiplas classificações

Se um parceiro puder ser cliente e fornecedor
simultaneamente, um único campo `TIPO_PARCEIRO`
poderá ser insuficiente.

Nesse cenário, poderá ser utilizada uma tabela
de associação entre parceiros e classificações.

### 9.2 Granularidade

É necessário definir o que representa cada linha
da `FATO_FINANCEIRO`.

Exemplos:

- Um lançamento financeiro
- Uma parcela de título
- Um pagamento
- Um recebimento

Essas granularidades não devem ser misturadas
sem uma regra de modelagem explícita.

### 9.3 Fluxo de Caixa

Para analisar fluxo de caixa realizado, é necessário
identificar as datas efetivas dos pagamentos e
recebimentos.

A data de lançamento não deve ser automaticamente
considerada como data de movimentação de caixa.

---

## 10. Checklist de Validação

- [ ] Confirmar o significado de parceiro no sistema de origem
- [ ] Identificar os tipos de parceiros existentes
- [ ] Validar a chave única do parceiro
- [ ] Verificar parceiros com múltiplas funções
- [ ] Identificar lançamentos sem parceiro
- [ ] Validar os relacionamentos
- [ ] Definir a granularidade da tabela fato
- [ ] Avaliar necessidade de histórico
- [ ] Validar regras com a área financeira
- [ ] Documentar exceções identificadas

---

## 11. Conclusão

A dimensão `DIM_PARCEIRO` tem como objetivo
centralizar a identificação dos participantes
das operações financeiras.

Sua utilização permite desenvolver análises
por cliente, fornecedor, prestador de serviços
e outros participantes, conforme as regras
de negócio estabelecidas.

A estrutura definitiva deverá ser validada
com os dados e requisitos reais do projeto.

---

## 12. Histórico de Versões

| Versão | Descrição |
|---|---|
| 1.0 | Estrutura inicial do MER Financeiro |
| 1.1 | Inclusão da documentação da entidade Parceiro |