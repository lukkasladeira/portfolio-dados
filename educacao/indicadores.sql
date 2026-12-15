-- ============================================================
-- PROJETO: ANÁLISE DE EVASÃO E PERMANÊNCIA ESCOLAR
-- Autor: Lucas Ladeira
-- Ferramentas: SQL e SQLite
-- ============================================================

-- O objetivo desta análise é investigar a relação entre
-- a frequência dos alunos nas primeiras oito aulas e a
-- evasão escolar, utilizando indicadores para apoiar a
-- tomada de decisão da coordenação pedagógica.


-- 1. CRIAÇÃO DA TABELA DE ALUNOS
-- ------------------------------------------------------------

-- Crio a tabela responsável pelo armazenamento dos dados
-- acadêmicos utilizados na análise.

-- Defino os tipos de dados e estabeleço restrições para
-- garantir a integridade e a consistência das informações.

CREATE TABLE alunos (

    -- Identificador único de cada aluno
    id INTEGER PRIMARY KEY,

    -- Idioma em que o aluno está matriculado
    idioma TEXT NOT NULL,

    -- Turno em que o aluno realiza as aulas
    turno TEXT NOT NULL,

    -- Quantidade de faltas nas primeiras oito aulas.
    -- Utilizo CHECK para impedir valores fora desse intervalo.
    faltas INTEGER NOT NULL
        CHECK (faltas BETWEEN 0 AND 8),

    -- Indicador de evasão escolar.
    -- 0 = permaneceu até o final do módulo
    -- 1 = desistiu após a oitava aula
    evasao INTEGER NOT NULL
        CHECK (evasao IN (0, 1))

);


-- 2. AGRUPAMENTO E CONSOLIDAÇÃO DOS DADOS
-- ------------------------------------------------------------

-- Crio uma VIEW para consolidar os dados dos alunos por
-- idioma, turno e quantidade de faltas.

-- Essa estrutura permite reutilizar os dados agrupados
-- em diferentes consultas e na construção do dashboard.

CREATE VIEW grupos AS

SELECT
    idioma,
    turno,
    faltas,

    -- Contabilizo o total de alunos de cada grupo.
    COUNT(*) AS alunos,

    -- Como a variável evasao possui valores 0 ou 1,
    -- utilizo SUM para calcular o total de desistências.
    SUM(evasao) AS saidas

FROM alunos

GROUP BY
    idioma,
    turno,
    faltas;


-- 3. SIMULAÇÃO DE CENÁRIOS DE INTERVENÇÃO PEDAGÓGICA
-- ------------------------------------------------------------

-- Crio uma segunda VIEW para comparar diferentes critérios
-- de acompanhamento dos alunos com base na frequência.

-- O objetivo é identificar quantos alunos precisariam ser
-- contatados pela equipe pedagógica e quantas desistências
-- posteriores estariam incluídas em cada cenário.

CREATE VIEW cenarios AS

-- Utilizo uma CTE (Common Table Expression) para definir
-- cinco limites mínimos de faltas para intervenção.

WITH limites(n) AS (

    VALUES
        (1),  -- Alunos com uma ou mais faltas
        (2),  -- Alunos com duas ou mais faltas
        (3),  -- Alunos com três ou mais faltas
        (4),  -- Alunos com quatro ou mais faltas
        (5)   -- Alunos com cinco ou mais faltas

)

SELECT

    -- Identifico o limite mínimo de faltas de cada cenário.
    n AS minimo,

    -- Calculo quantos alunos atendem ao critério de contato
    -- estabelecido em cada cenário.
    SUM(
        CASE
            WHEN faltas >= n THEN alunos
            ELSE 0
        END
    ) AS contatos,

    -- Calculo quantos alunos que posteriormente desistiram
    -- seriam incluídos na estratégia de acompanhamento.
    SUM(
        CASE
            WHEN faltas >= n THEN saidas
            ELSE 0
        END
    ) AS identificados,

    -- Identifico quantas desistências ficariam fora do
    -- critério de acompanhamento estabelecido.
    SUM(
        CASE
            WHEN faltas < n THEN saidas
            ELSE 0
        END
    ) AS fora_do_grupo

FROM grupos

-- Utilizo CROSS JOIN para combinar cada grupo de alunos
-- com os cinco limites de faltas definidos anteriormente.
-- Dessa forma, consigo comparar todos os cenários
-- em uma única consulta.

CROSS JOIN limites

GROUP BY n;


-- 4. CÁLCULO DOS INDICADORES DE DESEMPENHO (KPIs)
-- ------------------------------------------------------------

-- Nesta etapa, calculo os indicadores que permitirão avaliar
-- o alcance de cada estratégia de acompanhamento pedagógico.

-- Os principais indicadores analisados são:
--
-- • Quantidade mínima de faltas;
-- • Número de alunos a serem contatados;
-- • Número de desistências identificadas;
-- • Número de desistências fora do grupo;
-- • Taxa de evasão do grupo selecionado;
-- • Percentual de cobertura das desistências.


SELECT *,

    -- 4.1. TAXA DE EVASÃO DO GRUPO
    -- --------------------------------------------------------
    -- Calculo o percentual de alunos que desistiram entre
    -- aqueles que atendem ao critério de contato.
    --
    -- Fórmula:
    -- (Desistências identificadas / Alunos selecionados) × 100

    ROUND(
        100.0 * identificados
        / NULLIF(contatos, 0),
        1
    ) AS evasao_grupo_pct,


    -- 4.2. PERCENTUAL DE COBERTURA DAS DESISTÊNCIAS
    -- --------------------------------------------------------
    -- Calculo qual percentual do total de desistências
    -- estaria incluído em cada estratégia de acompanhamento.
    --
    -- Fórmula:
    -- (Desistências identificadas / Total de desistências) × 100

    ROUND(
        100.0 * identificados
        / NULLIF(identificados + fora_do_grupo, 0),
        1
    ) AS cobertura_pct

-- Utilizo NULLIF para evitar divisões por zero e ROUND
-- para apresentar os resultados com uma casa decimal.
-- O uso de 100.0 garante uma divisão com casas decimais.

FROM cenarios

-- Organizo os resultados em ordem crescente de faltas
-- para facilitar a comparação entre os cenários.

ORDER BY minimo ASC;
