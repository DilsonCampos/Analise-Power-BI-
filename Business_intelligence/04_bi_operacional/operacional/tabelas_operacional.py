"""Modelo inicial normalizado (3FN) para BI Operacional; SQLite sem dados fictícios."""
from pathlib import Path
import sqlite3
BANCO = Path(__file__).with_name('operacional_normalizado.db')
DDL = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS unidade_operacional (
 id_unidade INTEGER PRIMARY KEY, nome_unidade TEXT NOT NULL UNIQUE, ativo INTEGER NOT NULL DEFAULT 1 CHECK(ativo IN (0,1))
);
CREATE TABLE IF NOT EXISTS equipe (
 id_equipe INTEGER PRIMARY KEY, id_unidade INTEGER NOT NULL REFERENCES unidade_operacional(id_unidade), nome_equipe TEXT NOT NULL,
 UNIQUE(id_unidade,nome_equipe)
);
CREATE TABLE IF NOT EXISTS tipo_servico (
 id_tipo_servico INTEGER PRIMARY KEY, descricao TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS status_ordem (
 id_status INTEGER PRIMARY KEY, descricao TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS ordem_servico (
 id_ordem INTEGER PRIMARY KEY, numero_ordem TEXT NOT NULL UNIQUE,
 id_unidade INTEGER NOT NULL REFERENCES unidade_operacional(id_unidade),
 id_tipo_servico INTEGER NOT NULL REFERENCES tipo_servico(id_tipo_servico),
 id_status INTEGER NOT NULL REFERENCES status_ordem(id_status),
 data_abertura TEXT NOT NULL, prazo_previsto TEXT, data_conclusao TEXT,
 descricao TEXT,
 CHECK(data_conclusao IS NULL OR data_conclusao >= data_abertura)
);
CREATE TABLE IF NOT EXISTS atividade (
 id_atividade INTEGER PRIMARY KEY, id_ordem INTEGER NOT NULL REFERENCES ordem_servico(id_ordem),
 numero_atividade INTEGER NOT NULL CHECK(numero_atividade > 0), descricao TEXT NOT NULL,
 inicio_previsto TEXT, fim_previsto TEXT,
 UNIQUE(id_ordem,numero_atividade)
);
CREATE TABLE IF NOT EXISTS recurso (
 id_recurso INTEGER PRIMARY KEY, codigo TEXT NOT NULL UNIQUE, descricao TEXT NOT NULL,
 tipo_recurso TEXT NOT NULL CHECK(tipo_recurso IN ('PESSOA','EQUIPAMENTO','OUTRO'))
);
CREATE TABLE IF NOT EXISTS apontamento (
 id_apontamento INTEGER PRIMARY KEY, id_atividade INTEGER NOT NULL REFERENCES atividade(id_atividade),
 id_equipe INTEGER NOT NULL REFERENCES equipe(id_equipe), id_recurso INTEGER REFERENCES recurso(id_recurso),
 data_inicio TEXT NOT NULL, data_fim TEXT NOT NULL, horas NUMERIC NOT NULL CHECK(horas >= 0),
 CHECK(data_fim >= data_inicio)
);
CREATE TABLE IF NOT EXISTS ocorrencia (
 id_ocorrencia INTEGER PRIMARY KEY, id_ordem INTEGER NOT NULL REFERENCES ordem_servico(id_ordem),
 data_ocorrencia TEXT NOT NULL, descricao TEXT NOT NULL, severidade TEXT NOT NULL
 CHECK(severidade IN ('BAIXA','MEDIA','ALTA'))
);
CREATE INDEX IF NOT EXISTS idx_ordem_unidade ON ordem_servico(id_unidade);
CREATE INDEX IF NOT EXISTS idx_ordem_status ON ordem_servico(id_status);
CREATE INDEX IF NOT EXISTS idx_atividade_ordem ON atividade(id_ordem);
CREATE INDEX IF NOT EXISTS idx_apontamento_atividade ON apontamento(id_atividade);
CREATE INDEX IF NOT EXISTS idx_ocorrencia_ordem ON ocorrencia(id_ordem);
"""
def criar_banco(caminho=BANCO):
    with sqlite3.connect(caminho) as con:
        con.executescript(DDL)
        erros=con.execute('PRAGMA foreign_key_check').fetchall()
        if erros: raise RuntimeError(f'Erros de integridade: {erros}')
        total=con.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'").fetchone()[0]
    print(f'Banco criado: {caminho} ({total} tabelas)')
if __name__ == '__main__': criar_banco()
