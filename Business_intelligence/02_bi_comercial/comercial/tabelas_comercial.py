"""Cria o banco SQLite operacional do BI Comercial (modelo proposto em 3FN).

Uso: python tabelas_comercial.py
O banco comercial_normalizado.db será criado na pasta deste script.
Não insere dados de exemplo.
"""
from pathlib import Path
import sqlite3

ARQUIVO_BANCO = Path(__file__).with_name("comercial_normalizado.db")

SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS cliente (
    id_cliente INTEGER PRIMARY KEY,
    nome_cliente TEXT NOT NULL,
    tipo_pessoa TEXT NOT NULL CHECK (tipo_pessoa IN ('F','J')),
    documento TEXT UNIQUE,
    ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0,1))
);

CREATE TABLE IF NOT EXISTS vendedor (
    id_vendedor INTEGER PRIMARY KEY,
    nome_vendedor TEXT NOT NULL,
    ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0,1))
);

CREATE TABLE IF NOT EXISTS categoria_produto (
    id_categoria INTEGER PRIMARY KEY,
    nome_categoria TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS produto (
    id_produto INTEGER PRIMARY KEY,
    id_categoria INTEGER NOT NULL REFERENCES categoria_produto(id_categoria),
    descricao_produto TEXT NOT NULL,
    sku TEXT UNIQUE,
    ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0,1))
);

CREATE TABLE IF NOT EXISTS pedido (
    id_pedido INTEGER PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES cliente(id_cliente),
    id_vendedor INTEGER REFERENCES vendedor(id_vendedor),
    data_pedido TEXT NOT NULL,
    status_pedido TEXT NOT NULL CHECK (status_pedido IN ('ABERTO','FATURADO','CANCELADO'))
);

CREATE TABLE IF NOT EXISTS item_pedido (
    id_pedido INTEGER NOT NULL REFERENCES pedido(id_pedido),
    numero_item INTEGER NOT NULL CHECK (numero_item > 0),
    id_produto INTEGER NOT NULL REFERENCES produto(id_produto),
    quantidade NUMERIC NOT NULL CHECK (quantidade > 0),
    preco_unitario NUMERIC NOT NULL CHECK (preco_unitario >= 0),
    desconto_valor NUMERIC NOT NULL DEFAULT 0 CHECK (desconto_valor >= 0),
    PRIMARY KEY (id_pedido, numero_item),
    CHECK (desconto_valor <= quantidade * preco_unitario)
);

CREATE TABLE IF NOT EXISTS forma_pagamento (
    id_forma_pagamento INTEGER PRIMARY KEY,
    descricao TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS pagamento_pedido (
    id_pagamento INTEGER PRIMARY KEY,
    id_pedido INTEGER NOT NULL REFERENCES pedido(id_pedido),
    id_forma_pagamento INTEGER NOT NULL REFERENCES forma_pagamento(id_forma_pagamento),
    data_pagamento TEXT NOT NULL,
    valor_pago NUMERIC NOT NULL CHECK (valor_pago > 0)
);

CREATE INDEX IF NOT EXISTS idx_pedido_cliente ON pedido(id_cliente);
CREATE INDEX IF NOT EXISTS idx_pedido_vendedor ON pedido(id_vendedor);
CREATE INDEX IF NOT EXISTS idx_pedido_data ON pedido(data_pedido);
CREATE INDEX IF NOT EXISTS idx_produto_categoria ON produto(id_categoria);
CREATE INDEX IF NOT EXISTS idx_item_produto ON item_pedido(id_produto);
CREATE INDEX IF NOT EXISTS idx_pagamento_pedido ON pagamento_pedido(id_pedido);
"""


def criar_banco(caminho=ARQUIVO_BANCO):
    """Cria tabelas sem apagar dados existentes e verifica integridade referencial."""
    with sqlite3.connect(caminho) as conexao:
        conexao.executescript(SQL)
        erros = conexao.execute("PRAGMA foreign_key_check").fetchall()
        if erros:
            raise RuntimeError(f"Falhas de integridade: {erros}")
        tabelas = [r[0] for r in conexao.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )]
    print(f"Banco criado/verificado: {caminho}")
    print(f"Tabelas ({len(tabelas)}): {', '.join(tabelas)}")


if __name__ == "__main__":
    criar_banco()
