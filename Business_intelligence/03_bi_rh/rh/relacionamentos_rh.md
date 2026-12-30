# 📊 MER RH | Relacionamentos e Normalização

**Módulo:** `03_bi_rh`  
**Versão:** 1.0  
**Status:** Proposta, sujeita a validação

## 1. Objetivo

Representar colaboradores, contratos, histórico de lotação e folha de pagamento em tabelas normalizadas até a 3FN.

## 2. Entidades

| Entidade | Finalidade |
|---|---|
| `CARGO` | Cargos |
| `COLABORADOR` | Cadastro de colaboradores |
| `CONTRATO` | Vínculos de trabalho |
| `DEPARTAMENTO` | Departamentos |
| `FOLHA_PAGAMENTO` | Competências de folha |
| `LANCAMENTO_FOLHA` | Eventos da folha |
| `LOTACAO_HISTORICO` | Histórico de cargo e departamento |
| `RUBRICA` | Proventos e descontos |
| `TIPO_CONTRATO` | Tipos de vínculo |

## 3. Diagrama Entidade-Relacionamento (Mermaid)

```mermaid
erDiagram
    COLABORADOR ||--o{ CONTRATO : possui
    TIPO_CONTRATO ||--o{ CONTRATO : classifica
    CONTRATO ||--o{ LOTACAO_HISTORICO : possui
    CARGO ||--o{ LOTACAO_HISTORICO : ocupa
    DEPARTAMENTO ||--o{ LOTACAO_HISTORICO : aloca
    CONTRATO ||--o{ LANCAMENTO_FOLHA : recebe
    FOLHA_PAGAMENTO ||--o{ LANCAMENTO_FOLHA : contem
    RUBRICA ||--o{ LANCAMENTO_FOLHA : classifica
    CARGO {
        int id_cargo PK
        string nome_cargo
    }
    COLABORADOR {
        int id_colaborador PK
        string matricula
        string nome
        string data_admissao
        string data_desligamento
    }
    CONTRATO {
        int id_contrato PK
        int id_colaborador FK
        int id_tipo_contrato FK
        string inicio_vigencia
        string fim_vigencia
    }
    DEPARTAMENTO {
        int id_departamento PK
        string nome_departamento
    }
    FOLHA_PAGAMENTO {
        int id_folha PK
        string competencia
        string data_fechamento
        string status
    }
    LANCAMENTO_FOLHA {
        int id_lancamento PK
        int id_folha FK
        int id_contrato FK
        int id_rubrica FK
        decimal valor
    }
    LOTACAO_HISTORICO {
        int id_lotacao PK
        int id_contrato FK
        int id_departamento FK
        int id_cargo FK
        string inicio_vigencia
        string fim_vigencia
    }
    RUBRICA {
        int id_rubrica PK
        string codigo
        string descricao
        string natureza
    }
    TIPO_CONTRATO {
        int id_tipo_contrato PK
        string descricao
    }
```

## 4. Cardinalidades

| Principal | Dependente | Cardinalidade |
|---|---|---|
| COLABORADOR | CONTRATO | 1:N |
| TIPO_CONTRATO | CONTRATO | 1:N |
| CONTRATO | LOTACAO_HISTORICO | 1:N |
| CARGO | LOTACAO_HISTORICO | 1:N |
| DEPARTAMENTO | LOTACAO_HISTORICO | 1:N |
| CONTRATO | LANCAMENTO_FOLHA | 1:N |
| FOLHA_PAGAMENTO | LANCAMENTO_FOLHA | 1:N |
| RUBRICA | LANCAMENTO_FOLHA | 1:N |

## 5. Regras de normalização

- **1FN:** campos atômicos, sem listas de rubricas.
- **2FN:** atributos dependem integralmente das chaves.
- **3FN:** tabelas de domínio separadas; histórico de lotação evita repetição no cadastro.

## 6. Regras de negócio

- **RH001:** matrícula única por colaborador.
- **RH002:** contratos podem ter fim em aberto.
- **RH003:** mudanças de cargo e departamento criam períodos de lotação.
- **RH004:** períodos sobrepostos devem ser impedidos pela aplicação.
- **RH005:** cada lançamento associa contrato, competência e rubrica.
- **RH006:** natureza da rubrica define provento ou desconto.
- **RH007:** remuneração individual requer acesso restrito.

## 7. Preparação para Power BI

Modelo estrela proposto: `FATO_FOLHA`, `DIM_COLABORADOR`, `DIM_CARGO`, `DIM_DEPARTAMENTO`, `DIM_RUBRICA` e `DIM_COMPETENCIA`. Resolver cargo e departamento vigentes na competência.

## 8. Checklist

- [ ] Confirmar regras de contratos e lotações
- [ ] Validar rubricas e folha
- [ ] Revisar acesso e privacidade
- [ ] Conciliar indicadores de RH

## 9. Documentos relacionados

- [Dicionário de dados](DICIONARIO_DADOS_RH.md)
- [Script Python](tabelas_rh.py)
