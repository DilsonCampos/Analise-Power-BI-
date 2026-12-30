# 📊 MER Operacional | Relacionamentos e Normalização

**Projeto:** Business Intelligence com Power BI  
**Módulo:** `04_bi_operacional`  
**Versão:** 1.0  
**Status:** Proposta inicial

## 1. Objetivo

Modelar ordens de serviço, atividades, equipes, recursos, apontamentos e ocorrências para acompanhamento operacional.

## 2. Entidades

| Entidade | Finalidade |
|---|---|
| `APONTAMENTO` | Execução e horas apontadas |
| `ATIVIDADE` | Atividades das ordens de serviço |
| `EQUIPE` | Equipes por unidade |
| `OCORRENCIA` | Incidentes e impedimentos |
| `ORDEM_SERVICO` | Ordens de serviço |
| `RECURSO` | Recursos operacionais |
| `STATUS_ORDEM` | Estados das ordens |
| `TIPO_SERVICO` | Classificações de serviços |
| `UNIDADE_OPERACIONAL` | Unidades de operação |

## 3. Diagrama Mermaid

```mermaid
erDiagram
    UNIDADE_OPERACIONAL ||--o{ EQUIPE : possui
    UNIDADE_OPERACIONAL ||--o{ ORDEM_SERVICO : solicita
    TIPO_SERVICO ||--o{ ORDEM_SERVICO : classifica
    STATUS_ORDEM ||--o{ ORDEM_SERVICO : identifica
    ORDEM_SERVICO ||--o{ ATIVIDADE : contem
    ATIVIDADE ||--o{ APONTAMENTO : recebe
    EQUIPE ||--o{ APONTAMENTO : executa
    RECURSO |o--o{ APONTAMENTO : utiliza
    ORDEM_SERVICO ||--o{ OCORRENCIA : registra
    APONTAMENTO {
        int id_apontamento PK
        int id_atividade FK
        int id_equipe FK
        int id_recurso FK
        string data_inicio
        string data_fim
        decimal horas
    }
    ATIVIDADE {
        int id_atividade PK
        int id_ordem FK
        int numero_atividade
        string descricao
        string inicio_previsto
        string fim_previsto
    }
    EQUIPE {
        int id_equipe PK
        int id_unidade FK
        string nome_equipe
    }
    OCORRENCIA {
        int id_ocorrencia PK
        int id_ordem FK
        string data_ocorrencia
        string descricao
        string severidade
    }
    ORDEM_SERVICO {
        int id_ordem PK
        string numero_ordem
        int id_unidade FK
        int id_tipo_servico FK
        int id_status FK
        string data_abertura
        string prazo_previsto
        string data_conclusao
        string descricao
    }
    RECURSO {
        int id_recurso PK
        string codigo
        string descricao
        string tipo_recurso
    }
    STATUS_ORDEM {
        int id_status PK
        string descricao
    }
    TIPO_SERVICO {
        int id_tipo_servico PK
        string descricao
    }
    UNIDADE_OPERACIONAL {
        int id_unidade PK
        string nome_unidade
        int ativo
    }
```

## 4. Cardinalidades

| Origem | Destino | Regra |
|---|---|---|
| `recurso` | `apontamento` | 1:N via `id_recurso` |
| `equipe` | `apontamento` | 1:N via `id_equipe` |
| `atividade` | `apontamento` | 1:N via `id_atividade` |
| `ordem_servico` | `atividade` | 1:N via `id_ordem` |
| `unidade_operacional` | `equipe` | 1:N via `id_unidade` |
| `ordem_servico` | `ocorrencia` | 1:N via `id_ordem` |
| `status_ordem` | `ordem_servico` | 1:N via `id_status` |
| `tipo_servico` | `ordem_servico` | 1:N via `id_tipo_servico` |
| `unidade_operacional` | `ordem_servico` | 1:N via `id_unidade` |

## 5. Normalização

- **1FN:** informações de atividades e ocorrências em linhas separadas.
- **2FN:** atributos dependem da chave completa.
- **3FN:** status, tipos, unidades e recursos em tabelas independentes.

## 6. Regras de negócio

- **OP001:** cada ordem tem número único.
- **OP002:** cada atividade pertence a uma ordem.
- **OP003:** apontamento registra equipe, atividade, intervalo e horas.
- **OP004:** recurso pode ser opcional no apontamento.
- **OP005:** ocorrência possui severidade padronizada.
- **OP006:** validar status, conclusão, prazos e reabertura com a área operacional.

## 7. Integração Power BI

Criar `FATO_ORDENS` e `FATO_APONTAMENTOS` separadas, com dimensões de unidade, equipe, serviço, status e data. Evitar duplicar ordens em junções com múltiplas atividades.

## 8. Checklist

- [ ] Validar as entidades com o processo real
- [ ] Confirmar cardinalidades e chaves
- [ ] Testar datas, horas e prazos
- [ ] Conferir indicadores operacionais

## 9. Documentos relacionados

- [Dicionário de dados](dicionario_dados_operacional.md)
- [Script de criação das tabelas](tabelas_operacional.py)
