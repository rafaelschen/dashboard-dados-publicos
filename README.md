# Os 1.000 Melhores Filmes segundo o IMDb

Dashboard interativo feito a partir de uma base de dados pública, do arquivo bruto ao painel final: limpeza com **Python (Pandas)**, análise com **SQL** e visualização no **Power BI**.

![Visão geral do dashboard](powerbi/prints/01_visao_geral.png)

## Principais descobertas

1. **Drama domina a lista.** 724 dos 1.000 filmes (72%) têm drama entre os seus gêneros, mais que o triplo do segundo colocado, comédia (233).
2. **Quase metade da lista é recente.** 479 filmes foram lançados entre 2000 e 2019.
3. **Os filmes ficaram mais longos.** A duração média dos filmes da lista passou de 86 minutos nos anos 1920 para 128 minutos nos anos 2010.

> **Sobre os limites da base:** ela reúne apenas os filmes mais bem avaliados, então as notas são todas altas (média de 7,95) e os resultados descrevem esta lista, não o cinema em geral. A década de 2020 tem só 6 filmes, por isso ficou fora do gráfico de evolução.

## O painel

Todos os cartões e gráficos respondem aos filtros de gênero e de ano.

**Filtro por gênero (terror)**

![Dashboard filtrado por terror](powerbi/prints/02_filtro_terror.png)

**Filtro por período (1970 a 2020)**

![Dashboard filtrado a partir de 1970](powerbi/prints/03_filtro_anos_1970.png)

## Tecnologias

- **Python** e **Pandas**: limpeza e tratamento dos dados
- **SQL (SQLite)**: consultas analíticas
- **Power BI Desktop**: modelagem, medidas em DAX e painel interativo

## O que foi tratado nos dados

| Problema | Solução |
|---|---|
| Ano do filme *Apollo 13* veio como "PG" | Corrigido para 1995 |
| Duração como texto ("142 min") | Convertida para número |
| Faturamento como texto com vírgulas | Convertido para número |
| Faturamento e nota da crítica ausentes | Mantidos vazios, para não distorcer as médias |
| Classificação indicativa ausente | Preenchida com "Não informado" |
| Até 3 gêneros em um único campo | Separados em outra tabela, ligada pelo `id_filme` |

**Por que uma tabela só de gêneros?** Em 94% dos filmes, os gêneros aparecem em ordem alfabética. Usar apenas o primeiro esconderia gêneros como suspense e romance.

**Limitação conhecida:** a coluna `Ator_Principal` traz codiretores em alguns filmes, um erro da base original. Por isso, ela não é usada no painel.

## Estrutura

```
dashboard-dados-publicos/
├── dados/
│   ├── dados_brutos.csv      # arquivo original do Kaggle
│   ├── dados_limpos.csv      # um filme por linha
│   └── dados_generos.csv     # um par filme + gênero por linha
├── scripts/
│   ├── tratamento.py         # limpeza dos dados
│   ├── consultas.sql         # perguntas em SQL
│   └── rodar_consultas.py    # cria o banco e executa as consultas
├── powerbi/
│   ├── dashboard.pbix        # painel do Power BI
│   ├── tema_cinema.json      # tema de cores
│   └── prints/
└── README.md
```

## Como executar

```
pip install pandas
python scripts/tratamento.py
python scripts/rodar_consultas.py
```

Para explorar o painel, abra `powerbi/dashboard.pbix` no Power BI Desktop.

## Fonte dos dados

[IMDB Movies Dataset (Top 1000)](https://www.kaggle.com/datasets/harshitshankhdhar/imdb-dataset-of-top-1000-movies-and-tv-shows), disponível no Kaggle.
