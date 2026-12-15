-- Risco de crédito | Lucas Ladeira | SQLite
-- Comparo duas formas de medir a inadimplência em 30/06/2026.

-- 1. Estrutura da carteira
-- Registro um contrato por linha. Um cliente pode ter vários contratos.
CREATE TABLE carteira (
    id        INTEGER PRIMARY KEY,
    produto   TEXT NOT NULL,
    trimestre TEXT NOT NULL,
    saldo     INTEGER NOT NULL CHECK (saldo > 0),
    atraso    INTEGER NOT NULL CHECK (atraso >= 0)
);

-- 2. Regra de negócio
-- Incluo na contagem os contratos que atingiram exatamente 90 dias.
CREATE VIEW base AS
SELECT
    id, produto, trimestre, saldo, atraso,
    CASE WHEN atraso >= 90 THEN 1 ELSE 0 END AS evento
FROM carteira;

-- 3. Consolidação para o painel
-- Separo os contratos pelo trimestre de concessão e pelo produto.
-- A exposição inclui o saldo devedor inteiro de cada caso.
CREATE VIEW resumo AS
SELECT
    trimestre,
    produto,
    COUNT(*) AS contratos,
    SUM(evento) AS casos,
    SUM(saldo) AS total,
    SUM(saldo * evento) AS em_atraso
FROM base
GROUP BY trimestre, produto;

-- 4. Comparação entre produtos
-- Somo os valores antes de dividir para respeitar o tamanho de cada grupo.
-- A primeira taxa atribui o mesmo peso a cada contrato. A segunda usa o saldo.
CREATE VIEW indicadores AS
SELECT
    produto,
    SUM(contratos) AS quantidade,
    SUM(casos) AS atrasados,
    SUM(total) AS carteira_brl,
    SUM(em_atraso) AS atraso_brl,
    ROUND(100.0 * SUM(casos) / NULLIF(SUM(contratos), 0), 2) AS taxa_contratos,
    ROUND(100.0 * SUM(em_atraso) / NULLIF(SUM(total), 0), 2) AS taxa_saldo
FROM resumo
GROUP BY produto;

-- 5. Após a carga dos dados, ordeno os produtos pela exposição em reais.
SELECT * FROM indicadores ORDER BY atraso_brl DESC;
