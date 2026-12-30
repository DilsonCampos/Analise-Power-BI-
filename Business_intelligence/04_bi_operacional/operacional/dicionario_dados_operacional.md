# 📘 Dicionário de Dados | BI Operacional

**Projeto:** Business Intelligence com Power BI  
**Módulo:** `04_bi_operacional`  
**Versão:** 1.0  
**Status:** Modelo proposto, não validado com dados reais

## 1. Inventário

| Tabela | Finalidade |
|---|---|
| `apontamento` | Execução e horas apontadas |
| `atividade` | Atividades das ordens de serviço |
| `equipe` | Equipes por unidade |
| `ocorrencia` | Incidentes e impedimentos |
| `ordem_servico` | Ordens de serviço |
| `recurso` | Recursos operacionais |
| `status_ordem` | Estados das ordens |
| `tipo_servico` | Classificações de serviços |
| `unidade_operacional` | Unidades de operação |

## 2. Definição de campos

> Tipos conforme SQLite. Datas/horários em `TEXT` devem ser padronizados no formato ISO 8601. O banco não valida automaticamente a sintaxe das datas.

### `apontamento`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_apontamento` | `INTEGER` | PK | Id apontamento |
| `id_atividade` | `INTEGER` | FK → `atividade`; NOT NULL | Id atividade |
| `id_equipe` | `INTEGER` | FK → `equipe`; NOT NULL | Id equipe |
| `id_recurso` | `INTEGER` | FK → `recurso` | Id recurso |
| `data_inicio` | `TEXT` | Atributo; NOT NULL | Data inicio |
| `data_fim` | `TEXT` | Atributo; NOT NULL | Data fim |
| `horas` | `NUMERIC` | Atributo; NOT NULL | Horas |

### `atividade`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_atividade` | `INTEGER` | PK | Id atividade |
| `id_ordem` | `INTEGER` | FK → `ordem_servico`; NOT NULL | Id ordem |
| `numero_atividade` | `INTEGER` | Atributo; NOT NULL | Numero atividade |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |
| `inicio_previsto` | `TEXT` | Atributo | Inicio previsto |
| `fim_previsto` | `TEXT` | Atributo | Fim previsto |

### `equipe`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_equipe` | `INTEGER` | PK | Id equipe |
| `id_unidade` | `INTEGER` | FK → `unidade_operacional`; NOT NULL | Id unidade |
| `nome_equipe` | `TEXT` | Atributo; NOT NULL | Nome equipe |

### `ocorrencia`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_ocorrencia` | `INTEGER` | PK | Id ocorrencia |
| `id_ordem` | `INTEGER` | FK → `ordem_servico`; NOT NULL | Id ordem |
| `data_ocorrencia` | `TEXT` | Atributo; NOT NULL | Data ocorrencia |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |
| `severidade` | `TEXT` | Atributo; NOT NULL | Severidade |

### `ordem_servico`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_ordem` | `INTEGER` | PK | Id ordem |
| `numero_ordem` | `TEXT` | Atributo; NOT NULL | Numero ordem |
| `id_unidade` | `INTEGER` | FK → `unidade_operacional`; NOT NULL | Id unidade |
| `id_tipo_servico` | `INTEGER` | FK → `tipo_servico`; NOT NULL | Id tipo servico |
| `id_status` | `INTEGER` | FK → `status_ordem`; NOT NULL | Id status |
| `data_abertura` | `TEXT` | Atributo; NOT NULL | Data abertura |
| `prazo_previsto` | `TEXT` | Atributo | Prazo previsto |
| `data_conclusao` | `TEXT` | Atributo | Data conclusao |
| `descricao` | `TEXT` | Atributo | Descricao |

### `recurso`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_recurso` | `INTEGER` | PK | Id recurso |
| `codigo` | `TEXT` | Atributo; NOT NULL | Codigo |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |
| `tipo_recurso` | `TEXT` | Atributo; NOT NULL | Tipo recurso |

### `status_ordem`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_status` | `INTEGER` | PK | Id status |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |

### `tipo_servico`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_tipo_servico` | `INTEGER` | PK | Id tipo servico |
| `descricao` | `TEXT` | Atributo; NOT NULL | Descricao |

### `unidade_operacional`

| Campo | Tipo | Chave / restrição | Descrição |
|---|---|---|---|
| `id_unidade` | `INTEGER` | PK | Id unidade |
| `nome_unidade` | `TEXT` | Atributo; NOT NULL | Nome unidade |
| `ativo` | `INTEGER` | Atributo; NOT NULL; DEFAULT 1 | Ativo |

## 3. Chaves estrangeiras

| Tabela | Campo | Referência |
|---|---|---|
| `apontamento` | `id_recurso` | `recurso.id_recurso` |
| `apontamento` | `id_equipe` | `equipe.id_equipe` |
| `apontamento` | `id_atividade` | `atividade.id_atividade` |
| `atividade` | `id_ordem` | `ordem_servico.id_ordem` |
| `equipe` | `id_unidade` | `unidade_operacional.id_unidade` |
| `ocorrencia` | `id_ordem` | `ordem_servico.id_ordem` |
| `ordem_servico` | `id_status` | `status_ordem.id_status` |
| `ordem_servico` | `id_tipo_servico` | `tipo_servico.id_tipo_servico` |
| `ordem_servico` | `id_unidade` | `unidade_operacional.id_unidade` |

## 4. Regras de negócio

- Cada ordem possui número único, unidade, tipo de serviço e status.
- Cada atividade pertence a uma ordem; `numero_atividade` é único dentro da ordem.
- Apontamentos pertencem a uma atividade e a uma equipe; recurso é opcional.
- `horas >= 0`; conferir se corresponde ao intervalo de início/fim e como tratar pausas.
- Ocorrências registram severidade `BAIXA`, `MEDIA` ou `ALTA`.
- Evitar contar uma ordem repetidamente ao juntar atividades e apontamentos.
- Validar regras de prazo, conclusão, cancelamento e reabertura com a operação.

## 5. Normalização

- **1FN:** atividades, apontamentos e ocorrências são linhas independentes.
- **2FN:** atributos dependem da chave da respectiva entidade.
- **3FN:** status, tipo de serviço, unidade, equipe e recurso são cadastros separados.
- Confirmação formal depende das regras funcionais reais.

## 6. Modelo dimensional para Power BI

| Fato / dimensão | Granularidade proposta |
|---|---|
| `FATO_ORDENS` | Uma ordem por linha |
| `FATO_APONTAMENTOS` | Um apontamento por linha |
| `DIM_UNIDADE` | Uma unidade |
| `DIM_EQUIPE` | Uma equipe |
| `DIM_TIPO_SERVICO` | Um tipo de serviço |
| `DIM_STATUS` | Um status |
| `DIM_DATA` | Uma data |

## 7. Qualidade e segurança

- [ ] Validar identificadores e FKs
- [ ] Verificar horas e intervalos de execução
- [ ] Padronizar datas e horários
- [ ] Conferir regras de status e prazo
- [ ] Evitar dados pessoais desnecessários

## 8. Documentos relacionados

- [Relacionamentos](relacionamentos_operacional.md)
- [Script Python](tabelas_operacional.py)
