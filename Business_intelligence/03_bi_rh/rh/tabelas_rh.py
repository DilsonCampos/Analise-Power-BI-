"""Cria banco SQLite normalizado para o BI de Recursos Humanos, sem dados de exemplo."""
from pathlib import Path
import sqlite3

BANCO = Path(__file__).with_name('rh_normalizado.db')
SQL = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS colaborador (
 id_colaborador INTEGER PRIMARY KEY,
 matricula TEXT NOT NULL UNIQUE,
 nome TEXT NOT NULL,
 data_admissao TEXT NOT NULL,
 data_desligamento TEXT,
 CHECK(data_desligamento IS NULL OR data_desligamento >= data_admissao)
);
CREATE TABLE IF NOT EXISTS departamento (
 id_departamento INTEGER PRIMARY KEY,
 nome_departamento TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS cargo (
 id_cargo INTEGER PRIMARY KEY,
 nome_cargo TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS tipo_contrato (
 id_tipo_contrato INTEGER PRIMARY KEY,
 descricao TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS contrato (
 id_contrato INTEGER PRIMARY KEY,
 id_colaborador INTEGER NOT NULL REFERENCES colaborador(id_colaborador),
 id_tipo_contrato INTEGER NOT NULL REFERENCES tipo_contrato(id_tipo_contrato),
 inicio_vigencia TEXT NOT NULL,
 fim_vigencia TEXT,
 CHECK(fim_vigencia IS NULL OR fim_vigencia >= inicio_vigencia)
);
CREATE TABLE IF NOT EXISTS lotacao_historico (
 id_lotacao INTEGER PRIMARY KEY,
 id_contrato INTEGER NOT NULL REFERENCES contrato(id_contrato),
 id_departamento INTEGER NOT NULL REFERENCES departamento(id_departamento),
 id_cargo INTEGER NOT NULL REFERENCES cargo(id_cargo),
 inicio_vigencia TEXT NOT NULL,
 fim_vigencia TEXT,
 CHECK(fim_vigencia IS NULL OR fim_vigencia >= inicio_vigencia)
);
CREATE TABLE IF NOT EXISTS folha_pagamento (
 id_folha INTEGER PRIMARY KEY,
 competencia TEXT NOT NULL UNIQUE,
 data_fechamento TEXT,
 status TEXT NOT NULL CHECK(status IN ('ABERTA','FECHADA'))
);
CREATE TABLE IF NOT EXISTS rubrica (
 id_rubrica INTEGER PRIMARY KEY,
 codigo TEXT NOT NULL UNIQUE,
 descricao TEXT NOT NULL,
 natureza TEXT NOT NULL CHECK(natureza IN ('PROVENTO','DESCONTO'))
);
CREATE TABLE IF NOT EXISTS lancamento_folha (
 id_lancamento INTEGER PRIMARY KEY,
 id_folha INTEGER NOT NULL REFERENCES folha_pagamento(id_folha),
 id_contrato INTEGER NOT NULL REFERENCES contrato(id_contrato),
 id_rubrica INTEGER NOT NULL REFERENCES rubrica(id_rubrica),
 valor NUMERIC NOT NULL CHECK(valor >= 0)
);
CREATE INDEX IF NOT EXISTS idx_contrato_colaborador ON contrato(id_colaborador);
CREATE INDEX IF NOT EXISTS idx_lotacao_contrato ON lotacao_historico(id_contrato);
CREATE INDEX IF NOT EXISTS idx_lancamento_folha ON lancamento_folha(id_folha);
CREATE INDEX IF NOT EXISTS idx_lancamento_contrato ON lancamento_folha(id_contrato);
"""

def criar_banco(caminho=BANCO):
    with sqlite3.connect(caminho) as con:
        con.executescript(SQL)
        erros = con.execute('PRAGMA foreign_key_check').fetchall()
        if erros:
            raise RuntimeError(f'Erros de integridade: {erros}')
        nomes = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    print(f'Banco: {caminho}; tabelas ({len(nomes)}): {", ".join(nomes)}')

if __name__ == '__main__':
    criar_banco()
