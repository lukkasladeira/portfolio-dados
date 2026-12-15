# Onde o atraso pesa mais?
Lucas Ladeira · Estudo de portfólio com 12.000 contratos sintéticos

[Relatório em PDF](Credito_Lucas_Ladeira.pdf) · [Consultas SQL](analise.sql)

O crédito pessoal reúne 655 dos 1.050 contratos com 90 dias ou mais de atraso. Veículos tem 157 casos, mas concentra R$ 4.996.504 em saldo associado. Cada contrato em atraso nessa modalidade tem, em média, 6,7 vezes o saldo de um contrato em atraso no crédito pessoal.

## Reproduzir no Mac

Abra Painel.html localmente e altere o trimestre de contratação. O painel usa JavaScript e funciona offline. Para reproduzir os números com Python 3.10 ou superior, abra o Terminal na pasta extraída e rode:

    python3 executar.py

Sem pacotes externos. O script recria carteira.csv e Painel.html usando modelo.html. O PDF é uma publicação estática da visão geral. O SQL roda em SQLite em memória. Para consultar a base no DBeaver, crie um banco SQLite, execute analise.sql, importe carteira.csv na tabela carteira usando o cabeçalho e rode:

    SELECT * FROM indicadores ORDER BY atraso_brl DESC;

## Dados e controles

Cada linha é um contrato ativo em 30/06/2026. id é chave única, produto identifica a modalidade, trimestre indica a concessão em 2025, saldo é o saldo devedor em reais inteiros e atraso é o número de dias em atraso. Não há identificador de cliente. Os totais do painel são calculados sobre a soma dos numeradores e denominadores.

O gerador usa semente 42 e define faixas de saldo e probabilidades distintas por modalidade e trimestre. Não há dados pessoais ou de bancos reais. As diferenças são intencionais para demonstrar a ponderação. Não se pode inferir causalidade, tendência temporal, perda esperada ou risco individual.

O banco rejeita chaves repetidas, nulos, saldos não positivos e atrasos negativos. O script confronta os agregados SQL com as contagens e saldos em Python, incluindo os 16 grupos esperados.

## Conferência independente
    SELECT count(*) AS contratos, sum(evento) AS casos,
           sum(saldo) AS carteira, sum(saldo*evento) AS exposicao
    FROM base;

Resultado esperado na versão incluída: 12000 | 1050 | 168204162 | 11421631.

Projeto desenvolvido com apoio de IA na geração dos dados, programação e apresentação.
