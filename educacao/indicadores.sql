CREATE TABLE alunos(id INTEGER PRIMARY KEY, idioma TEXT NOT NULL, turno TEXT NOT NULL, faltas INTEGER NOT NULL CHECK(faltas BETWEEN 0 AND 8), evasao INTEGER NOT NULL CHECK(evasao IN (0,1)));
CREATE VIEW grupos AS SELECT idioma, turno, faltas, COUNT(*) AS alunos, SUM(evasao) AS saidas FROM alunos GROUP BY idioma,turno,faltas;
CREATE VIEW cenarios AS
WITH limites(n) AS (VALUES(1),(2),(3),(4),(5))
SELECT n AS minimo, SUM(CASE WHEN faltas>=n THEN alunos ELSE 0 END) AS contatos,
SUM(CASE WHEN faltas>=n THEN saidas ELSE 0 END) AS identificados,
SUM(CASE WHEN faltas<n THEN saidas ELSE 0 END) AS fora_do_grupo
FROM grupos CROSS JOIN limites GROUP BY n;
SELECT *, ROUND(100.0*identificados/NULLIF(contatos,0),1) AS evasao_grupo_pct,
ROUND(100.0*identificados/NULLIF(identificados+fora_do_grupo,0),1) AS cobertura_pct FROM cenarios;
