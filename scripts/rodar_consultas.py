"""
Cria o banco SQLite a partir dos CSVs limpos e roda as consultas de consultas.sql.

Rode o tratamento.py antes deste script.
"""

import sqlite3
from pathlib import Path

import pandas as pd

PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_DADOS = PASTA_PROJETO / "dados"
ARQUIVO_BANCO = PASTA_DADOS / "filmes.db"
ARQUIVO_SQL = PASTA_PROJETO / "scripts" / "consultas.sql"

conexao = sqlite3.connect(ARQUIVO_BANCO)

# 1. Cada CSV vira uma tabela do banco ------------------------------------------
# if_exists="replace": se a tabela já existir, ela é recriada do zero.
filmes = pd.read_csv(PASTA_DADOS / "dados_limpos.csv")
generos = pd.read_csv(PASTA_DADOS / "dados_generos.csv")
filmes.to_sql("filmes", conexao, index=False, if_exists="replace")
generos.to_sql("generos", conexao, index=False, if_exists="replace")

# 2. Roda cada consulta do arquivo .sql -----------------------------------------
# O ponto e vírgula marca o fim de cada consulta, então não use ";" em comentários.
for consulta in ARQUIVO_SQL.read_text(encoding="utf-8").split(";"):
    if not consulta.strip():
        continue

    # Mostra a pergunta, que está escrita no comentário acima da consulta.
    for linha in consulta.splitlines():
        if linha.startswith("-- PERGUNTA"):
            print("\n" + linha.removeprefix("-- "))

    print(pd.read_sql(consulta, conexao).to_string(index=False))

conexao.close()
