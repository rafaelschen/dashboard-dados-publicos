-- Consultas analíticas: IMDb Top 1000 filmes (SQLite)
-- Tabelas:
--   filmes  -> um filme por linha
--   generos -> um par (filme, gênero) por linha, ligado a filmes por id_filme


-- PERGUNTA 1: Quantos filmes existem na base e qual é a média geral?
SELECT
    COUNT(*)                   AS total_filmes,
    ROUND(AVG(Nota_IMDb), 2)   AS nota_media,
    ROUND(AVG(Duracao_min), 0) AS duracao_media_min
FROM filmes;


-- PERGUNTA 2: Quais são os 10 filmes mais bem avaliados?
-- Em caso de empate na nota, vem primeiro o filme com mais votos.
SELECT
    Titulo,
    Ano,
    Nota_IMDb,
    Votos
FROM filmes
ORDER BY Nota_IMDb DESC, Votos DESC
LIMIT 10;


-- PERGUNTA 3: Quantos filmes cada gênero tem e qual é a nota média de cada um?
-- Um filme com 3 gêneros conta nos 3, então a soma passa de 1.000.
SELECT
    generos.Genero,
    COUNT(*)                        AS total_filmes,
    ROUND(AVG(filmes.Nota_IMDb), 2) AS nota_media
FROM generos
JOIN filmes ON filmes.id_filme = generos.id_filme
GROUP BY generos.Genero
ORDER BY total_filmes DESC;


-- PERGUNTA 4: Como a quantidade de filmes e a nota média mudaram a cada década?
SELECT
    Decada,
    COUNT(*)                   AS total_filmes,
    ROUND(AVG(Nota_IMDb), 2)   AS nota_media,
    ROUND(AVG(Duracao_min), 0) AS duracao_media_min
FROM filmes
GROUP BY Decada
ORDER BY Decada;


-- PERGUNTA 5: Quais são os 10 filmes mais bem avaliados de um gênero?
-- Para ver outro gênero, troque 'Horror' na linha do WHERE.
SELECT
    filmes.Titulo,
    filmes.Ano,
    filmes.Nota_IMDb,
    filmes.Generos
FROM filmes
JOIN generos ON generos.id_filme = filmes.id_filme
WHERE generos.Genero = 'Horror'
ORDER BY filmes.Nota_IMDb DESC, filmes.Votos DESC
LIMIT 10;
