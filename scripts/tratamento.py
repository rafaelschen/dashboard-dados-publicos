"""
Tratamento dos dados: IMDb Top 1000 filmes.

Lê dados/dados_brutos.csv, limpa os dados e salva dois arquivos:
- dados/dados_limpos.csv  -> um filme por linha
- dados/dados_generos.csv -> um par (filme, gênero) por linha
"""

from pathlib import Path

import pandas as pd

# Caminhos dos arquivos, calculados a partir da pasta deste script.
# Assim o script funciona de qualquer pasta de onde for rodado.
PASTA_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_BRUTO = PASTA_PROJETO / "dados" / "dados_brutos.csv"
ARQUIVO_LIMPO = PASTA_PROJETO / "dados" / "dados_limpos.csv"
ARQUIVO_GENEROS = PASTA_PROJETO / "dados" / "dados_generos.csv"


# ---------------------------------------------------------------------------
# BLOCO 1: Carregar e inspecionar os dados
# ---------------------------------------------------------------------------

df = pd.read_csv(ARQUIVO_BRUTO)

print("=== Tamanho da tabela (linhas, colunas) ===")
print(df.shape)

print("\n=== Colunas e tipos de dados ===")
df.info()

print("\n=== Valores vazios por coluna ===")
print(df.isnull().sum())

print("\n=== Linhas 100% duplicadas ===")
print(df.duplicated().sum())

print("\n=== Títulos que aparecem mais de uma vez ===")
repetidos = df[df.duplicated(subset="Series_Title", keep=False)]
print(repetidos[["Series_Title", "Released_Year", "Director", "IMDB_Rating"]])


# ---------------------------------------------------------------------------
# BLOCO 2: Limpeza
# ---------------------------------------------------------------------------

# 2.1 Ano de lançamento -------------------------------------------------------
# O filme "Apollo 13" veio com "PG" no lugar do ano. O ano correto é 1995.
df.loc[df["Series_Title"] == "Apollo 13", "Released_Year"] = "1995"

# Agora que todos os anos são números, convertemos a coluna de texto para inteiro.
df["Released_Year"] = df["Released_Year"].astype(int)

# 2.2 Duração -----------------------------------------------------------------
# A duração vem como texto ("142 min"). Tiramos o " min" e convertemos para inteiro.
df["Runtime"] = df["Runtime"].str.replace(" min", "").astype(int)

print("\n=== Depois da limpeza: ano e duração ===")
print(df[["Series_Title", "Released_Year", "Runtime"]].head())
print(df[["Released_Year", "Runtime"]].dtypes)

# 2.3 Faturamento -------------------------------------------------------------
# O faturamento vem como texto com vírgulas ("28,341,469").
# Tiramos as vírgulas e convertemos para número.
# Os 169 filmes sem faturamento continuam VAZIOS de propósito: preencher com 0
# diria que o filme não faturou nada, e apagar as linhas perderia 17% dos filmes.
# "Int64" (com I maiúsculo) é um tipo de número inteiro que aceita vazios.
df["Gross"] = df["Gross"].str.replace(",", "").astype("Int64")

print("\n=== Depois da limpeza: faturamento ===")
print(df[["Series_Title", "Gross"]].head())
print("Tipo:", df["Gross"].dtype)
print("Vazios:", df["Gross"].isnull().sum())

# 2.4 Nota da crítica (Meta_score) --------------------------------------------
# Vem como número com casa decimal (80.0), mas a nota é sempre inteira (0 a 100).
# Mesma regra do faturamento: os 157 vazios continuam vazios.
df["Meta_score"] = df["Meta_score"].astype("Int64")

# 2.5 Classificação indicativa (Certificate) ----------------------------------
# É uma coluna de TEXTO (ex.: "A", "UA", "PG"). Aqui o vazio vira um texto
# explícito, para aparecer como uma opção própria nos filtros do Power BI.
df["Certificate"] = df["Certificate"].fillna("Não informado")

print("\n=== Depois da limpeza: Meta_score e Certificate ===")
print("Meta_score - tipo:", df["Meta_score"].dtype, "| vazios:", df["Meta_score"].isnull().sum())
print("Certificate - vazios:", df["Certificate"].isnull().sum())
print(df["Certificate"].value_counts())

# 2.6 Gêneros -----------------------------------------------------------------
# Um filme pode ter até 3 gêneros num campo só ("Action, Crime, Drama"), e 94%
# deles estão em ordem alfabética. Usar só o primeiro gênero distorceria a
# contagem (Drama, Thriller e Romance ficariam sub-representados).
# Solução: uma TABELA SEPARADA, com uma linha para cada par filme + gênero.

# Primeiro, cada filme ganha um número de identificação único (1 a 1000).
# É ele que liga a tabela de filmes à tabela de gêneros.
df.insert(0, "id_filme", range(1, len(df) + 1))

# split(", ") transforma "Action, Crime, Drama" em uma lista: [Action, Crime, Drama].
# explode() cria uma linha para cada item da lista.
generos = df[["id_filme", "Genre"]].copy()
generos["Genero"] = generos["Genre"].str.split(", ")
generos = generos.explode("Genero")[["id_filme", "Genero"]]
generos["Genero"] = generos["Genero"].str.strip()

print("\n=== Tabela de gêneros ===")
print("Linhas:", len(generos), "| Gêneros diferentes:", generos["Genero"].nunique())
print(generos.head(6))
print("\nFilmes por gênero (top 10):")
print(generos["Genero"].value_counts().head(10))


# ---------------------------------------------------------------------------
# BLOCO 3: Organizar e salvar
# ---------------------------------------------------------------------------

# 3.1 Coluna nova: década ------------------------------------------------------
# 1994 // 10 = 199 (divisão inteira) -> 199 * 10 = 1990.
df["Decada"] = (df["Released_Year"] // 10) * 10

# 3.2 Escolher as colunas e traduzir os nomes ----------------------------------
# Ficam de fora: link do pôster, sinopse e atores 2 a 4 (não viram gráficos).
colunas = {
    "id_filme": "id_filme",
    "Series_Title": "Titulo",
    "Released_Year": "Ano",
    "Decada": "Decada",
    "Genre": "Generos",
    "Certificate": "Classificacao",
    "Runtime": "Duracao_min",
    "IMDB_Rating": "Nota_IMDb",
    "Meta_score": "Nota_Critica",
    "No_of_Votes": "Votos",
    "Gross": "Faturamento_USD",
    "Director": "Diretor",
    "Star1": "Ator_Principal",
}
filmes = df[list(colunas.keys())].rename(columns=colunas)

# 3.3 Salvar -------------------------------------------------------------------
# index=False: não salva a numeração interna do Pandas.
# utf-8-sig: garante que acentos ("Não informado") abram certo no Power BI e no Excel.
filmes.to_csv(ARQUIVO_LIMPO, index=False, encoding="utf-8-sig")
generos.to_csv(ARQUIVO_GENEROS, index=False, encoding="utf-8-sig")

print("\n=== Arquivos salvos ===")
print(f"{ARQUIVO_LIMPO.name}: {filmes.shape[0]} linhas x {filmes.shape[1]} colunas")
print(f"{ARQUIVO_GENEROS.name}: {generos.shape[0]} linhas x {generos.shape[1]} colunas")
print("\nPrévia de", ARQUIVO_LIMPO.name)
print(filmes.head(3).to_string())
