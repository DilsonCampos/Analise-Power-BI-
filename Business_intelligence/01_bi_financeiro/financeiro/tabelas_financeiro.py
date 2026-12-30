"""Cria um banco financeiro SQLite normalizado (3FN), sem dados fictícios."""
from pathlib import Path
import sqlite3

DESTINO = Path(__file__).with_name('financeiro_normalizado.db')

DDL = '''
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS tipo_parceiro (
 id_tipo_parceiro INTEGER PRIMARY KEY,
 descricao TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS parceiro (
 id_parceiro INTEGER PRIMARY KEY,
 nome TEXT NOT NULL,
 tipo_pessoa TEXT NOT NULL CHECK(tipo_pessoa IN ('F','J')),
 documento TEXT UNIQUE,
 data_cadastro TEXT,
 ativo INTEGER NOT NULL DEFAULT 1 CHECK(ativo IN (0,1))
);
CREATE TABLE IF NOT EXISTS parceiro_tipo (
 id_parceiro INTEGER NOT NULL REFERENCES parceiro(id_parceiro),
 id_tipo_parceiro INTEGER NOT NULL REFERENCES tipo_parceiro(id_tipo_parceiro),
 PRIMARY KEY(id_parceiro,id_tipo_parceiro)
);
CREATE TABLE IF NOT EXISTS endereco (
 id_endereco INTEGER PRIMARY KEY,
 logradouro TEXT NOT NULL,
 numero TEXT,
 complemento TEXT,
 bairro TEXT,
 cidade TEXT NOT NULL,
 uf TEXT NOT NULL,
 cep TEXT
);
CREATE TABLE IF NOT EXISTS parceiro_endereco (
 id_parceiro INTEGER NOT NULL REFERENCES parceiro(id_parceiro),
 id_endereco INTEGER NOT NULL REFERENCES endereco(id_endereco),
 tipo_endereco TEXT NOT NULL DEFAULT 'PRINCIPAL',
 PRIMARY KEY(id_parceiro,id_endereco)
);
CREATE TABLE IF NOT EXISTS categoria_financeira (
 id_categoria INTEGER PRIMARY KEY,
 descricao TEXT NOT NULL UNIQUE,
 natureza TEXT NOT NULL CHECK(natureza IN ('RECEITA','DESPESA')),
 id_categoria_pai INTEGER REFERENCES categoria_financeira(id_categoria)
);
CREATE TABLE IF NOT EXISTS centro_custo (
 id_centro_custo INTEGER PRIMARY KEY,
 codigo TEXT NOT NULL UNIQUE,
 descricao TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS conta_financeira (
 id_conta INTEGER PRIMARY KEY,
 descricao TEXT NOT NULL,
 tipo_conta TEXT NOT NULL CHECK(tipo_conta IN ('BANCO','CAIXA')),
 instituicao_parceiro_id INTEGER REFERENCES parceiro(id_parceiro),
 agencia TEXT,
 numero_conta TEXT,
 ativo INTEGER NOT NULL DEFAULT 1 CHECK(ativo IN (0,1))
);
CREATE TABLE IF NOT EXISTS titulo (
 id_titulo INTEGER PRIMARY KEY,
 numero_documento TEXT,
 natureza TEXT NOT NULL CHECK(natureza IN ('PAGAR','RECEBER')),
 id_parceiro INTEGER REFERENCES parceiro(id_parceiro),
 id_categoria INTEGER NOT NULL REFERENCES categoria_financeira(id_categoria),
 id_centro_custo INTEGER REFERENCES centro_custo(id_centro_custo),
 data_emissao TEXT NOT NULL,
 descricao TEXT
);
CREATE TABLE IF NOT EXISTS parcela (
 id_parcela INTEGER PRIMARY KEY,
 id_titulo INTEGER NOT NULL REFERENCES titulo(id_titulo),
 numero_parcela INTEGER NOT NULL CHECK(numero_parcela > 0),
 vencimento TEXT NOT NULL,
 valor_previsto NUMERIC NOT NULL CHECK(valor_previsto >= 0),
 UNIQUE(id_titulo, numero_parcela)
);
CREATE TABLE IF NOT EXISTS movimento_financeiro (
 id_movimento INTEGER PRIMARY KEY,
 id_parcela INTEGER REFERENCES parcela(id_parcela),
 id_conta INTEGER NOT NULL REFERENCES conta_financeira(id_conta),
 data_movimento TEXT NOT NULL,
 tipo_movimento TEXT NOT NULL CHECK(tipo_movimento IN ('ENTRADA','SAIDA')),
 valor NUMERIC NOT NULL CHECK(valor > 0),
 descricao TEXT
);
CREATE INDEX IF NOT EXISTS idx_titulo_parceiro ON titulo(id_parceiro);
CREATE INDEX IF NOT EXISTS idx_parcela_vencimento ON parcela(vencimento);
CREATE INDEX IF NOT EXISTS idx_movimento_data ON movimento_financeiro(data_movimento);
CREATE INDEX IF NOT EXISTS idx_movimento_parcela ON movimento_financeiro(id_parcela);
'''

def criar_banco(destino=DESTINO):
    with sqlite3.connect(destino) as con:
        con.executescript(DDL)
        con.execute('PRAGMA foreign_keys = ON')
        problemas = con.execute('PRAGMA foreign_key_check').fetchall()
        if problemas:
            raise RuntimeError(f'Integridade referencial inválida: {problemas}')
        tabelas = con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
        print(f'Banco criado: {destino}')
        print(f'Tabelas ({len(tabelas)}): ' + ', '.join(nome for (nome,) in tabelas))

if __name__ == '__main__':
    criar_banco()
