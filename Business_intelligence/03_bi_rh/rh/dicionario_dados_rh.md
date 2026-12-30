# 📘 Dicionário de Dados | BI RH

**Versão:** 1.0  
**Status:** Modelo proposto, a validar com o sistema de origem

## 1. Inventário

| Tabela | Finalidade |
|---|---|
| `cargo` | Cargos |
| `colaborador` | Cadastro de colaboradores |
| `contrato` | Vínculos de trabalho |
| `departamento` | Departamentos |
| `folha_pagamento` | Competências de folha |
| `lancamento_folha` | Eventos da folha |
| `lotacao_historico` | Histórico de cargo e departamento |
| `rubrica` | Proventos e descontos |
| `tipo_contrato` | Tipos de vínculo |

## 2. Campos

> Tipos conforme SQLite. Datas em `TEXT` devem seguir `AAAA-MM-DD`; competência em `AAAA-MM`.

### `cargo`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_cargo` | `INTEGER` | PK | Id cargo |
| `nome_cargo` | `TEXT` | Atributo; NOT NULL | Nome cargo |

### `colaborador`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_colaborador` | `INTEGER` | PK | Id colaborador |
| `matricula` | `TEXT` | Atributo; NOT NULL | Matricula |
| `nome` | `TEXT` | Atributo; NOT NULL | Nome |
| `data_admissao` | `TEXT` | Atributo; NOT NULL | Data admissao |
| `data_desligamento` | `TEXT` | Atributo | Data desligamento |

### `contrato`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_contrato` | `INTEGER` | PK | Id contrato |
| `id_colaborador` | `INTEGER` | FK → `colaborador`; NOT NULL | Id colaborador |
| `id_tipo_contrato` | `INTEGER` | FK → `tipo_contrato`; NOT NULL | Id tipo contrato |
| `inicio_vigencia` | `TEXT` | Atributo; NOT NULL | Inicio vigencia |
| `fim_vigencia` | `TEXT` | Atributo | Fim vigencia |

### `departamento`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_departamento` | `INTEGER` | PK | Id departamento |
| `nome_departamento` | `TEXT` | Atributo; NOT NULL | Nome departamento |

### `folha_pagamento`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_folha` | `INTEGER` | PK | Id folha |
| `competencia` | `TEXT` | Atributo; NOT NULL | Competencia |
| `data_fechamento` | `TEXT` | Atributo | Data fechamento |
| `status` | `TEXT` | Atributo; NOT NULL | Status |

### `lancamento_folha`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_lancamento` | `INTEGER` | PK | Id lancamento |
| `id_folha` | `INTEGER` | FK → `folha_pagamento`; NOT NULL | Id folha |
| `id_contrato` | `INTEGER` | FK → `contrato`; NOT NULL | Id contrato |
| `id_rubrica` | `INTEGER` | FK → `rubrica`; NOT NULL | Id rubrica |
| `valor` | `NUMERIC` | Atributo; NOT NULL | Valor |

### `lotacao_historico`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_lotacao` | `INTEGER` | PK | Id lotacao |
| `id_contrato` | `INTEGER` | FK → `contrato`; NOT NULL | Id contrato |
| `id_departamento` | `INTEGER` | FK → `departamento`; NOT NULL | Id departamento |
| `id_cargo` | `INTEGER` | FK → `cargo`; NOT NULL | Id cargo |
| `inicio_vigencia` | `TEXT` | Atributo; NOT NULL | Inicio vigencia |
| `fim_vigencia` | `TEXT` | Atributo | Fim vigencia |

### `rubrica`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_rubrica` | `INTEGER` | PK | Id rubrica |
| `codigo` | `TEXT` | Atributo; NOT NULL | Codigo |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |
| `natureza` | `TEXT` | Atributo; NOT NULL | Natureza |

### `tipo_contrato`

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `id_tipo_contrato` | `INTEGER` | PK | Id tipo contrato |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |

## 3. Chaves estrangeiras

| Tabela | Campo | Referência |
|---|---|---|
| `contrato` | `id_tipo_contrato` | `tipo_contrato.id_tipo_contrato` |
| `contrato` | `id_colaborador` | `colaborador.id_colaborador` |
| `lancamento_folha` | `id_rubrica` | `rubrica.id_rubrica` |
| `lancamento_folha` | `id_contrato` | `contrato.id_contrato` |
| `lancamento_folha` | `id_folha` | `folha_pagamento.id_folha` |
| `lotacao_historico` | `id_cargo` | `cargo.id_cargo` |
| `lotacao_historico` | `id_departamento` | `departamento.id_departamento` |
| `lotacao_historico` | `id_contrato` | `contrato.id_contrato` |

## 4. Regras de negócio

- Matrícula única por colaborador.
- Contratos e lotações possuem datas de início e fim; fim não deve anteceder início.
- Sobreposições de vigência precisam ser validadas pela aplicação.
- Rubricas são classificadas como `PROVENTO` ou `DESCONTO`.
- Valores de lançamentos são não negativos.
- A folha tem status `ABERTA` ou `FECHADA`; bloquear alterações em folhas fechadas na aplicação.
- Salário líquido proposto: proventos menos descontos, após validação com a folha real.

## 5. Normalização

- **1FN:** valores atômicos e eventos de folha em linhas separadas.
- **2FN:** atributos dependem da chave completa de cada entidade.
- **3FN:** cargos, departamentos, tipos contratuais e rubricas são cadastros independentes.
- A validação formal depende das regras funcionais reais.

## 6. Segurança

- Tratar remuneração individual como informação restrita.
- Evitar dados pessoais desnecessários e controlar acesso por perfil.
- Considerar RLS e agregação no Power BI.

## 7. Modelo dimensional sugerido

- `FATO_FOLHA`: um lançamento de rubrica por contrato e competência.
- `DIM_COLABORADOR`, `DIM_CARGO`, `DIM_DEPARTAMENTO`, `DIM_RUBRICA`, `DIM_COMPETENCIA`.
- Resolver a lotação vigente antes da carga analítica para evitar duplicação.

## 8. Checklist

- [ ] Validar contratos, lotações e competências
- [ ] Conciliar proventos e descontos
- [ ] Revisar permissões
- [ ] Testar integridade e datas

## 9. Documentos relacionados

- [Relacionamentos](relacionamentos.md)
- [Script das tabelas](tabelas_rh.py)
