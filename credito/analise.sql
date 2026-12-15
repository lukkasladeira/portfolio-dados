-- Valores em reais. Uma linha por contrato na data de referência.
CREATE TABLE carteira(id INTEGER PRIMARY KEY, produto TEXT NOT NULL,
 trimestre TEXT NOT NULL, saldo INTEGER NOT NULL CHECK(saldo>0),
 atraso INTEGER NOT NULL CHECK(atraso>=0));
-- Carregar carteira.csv antes de consultar as visões.
CREATE VIEW base AS SELECT *, CASE WHEN atraso>=90 THEN 1 ELSE 0 END AS evento FROM carteira;
CREATE VIEW resumo AS
SELECT trimestre, produto, count(*) AS contratos, sum(evento) AS casos,
 sum(saldo) AS total, sum(saldo*evento) AS em_atraso
FROM base GROUP BY trimestre, produto;
CREATE VIEW indicadores AS
SELECT produto, sum(contratos) AS quantidade, sum(casos) AS atrasados,
 sum(total) AS carteira_brl, sum(em_atraso) AS atraso_brl,
 round(100.0*sum(casos)/sum(contratos),2) AS taxa_contratos,
 round(100.0*sum(em_atraso)/sum(total),2) AS taxa_saldo
FROM resumo GROUP BY produto;
SELECT * FROM indicadores ORDER BY atraso_brl DESC;
