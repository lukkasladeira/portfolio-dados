# Risco de crédito | Onde o atraso pesa mais?

[Relatório executivo em PDF](Credito_Lucas_Ladeira.pdf) · [Base CSV](carteira.csv) · [SQL](analise.sql) · [Python](executar.py) · [Painel HTML](Painel.html)

## Decisão de negócio

Na posição simulada de 30/06/2026, **1.050 dos 12.000 contratos** têm 90 dias ou mais de atraso. Para dimensionar o atendimento, contei os contratos nessa situação. Para medir a exposição, somei o saldo devedor desses contratos, incluindo parcelas a vencer.

## Resultados por modalidade

| Modalidade | Contratos | Casos 90+ | Taxa por contrato | Saldo 90+ (R$) | Taxa por saldo |
|---|---:|---:|---:|---:|---:|
| Pessoal | 4.806 | 655 | 13,63% | 3.094.718 | 13,39% |
| Reforma | 1.822 | 167 | 9,17% | 2.609.855 | 9,27% |
| Veículos | 2.949 | 157 | 5,32% | 4.996.504 | 5,44% |
| Consignado | 2.423 | 71 | 2,93% | 720.554 | 2,87% |
| **Total** | **12.000** | **1.050** | **8,75%** | **11.421.631** | **6,79%** |

Cada taxa usa o total da respectiva modalidade. No consolidado, o denominador financeiro é R$ 168.204.162. O saldo associado ao atraso inclui valores a vencer e não equivale a perda.

## Recomendação e limites

Priorizar o crédito pessoal ao planejar o volume de atendimentos e acompanhar veículos pelo saldo exposto. Entre os casos de atraso, o saldo médio de veículos é 6,7 vezes o de crédito pessoal. Para comparar safras, seria preciso observar grupos com o mesmo tempo desde a concessão.

Os parâmetros de saldo e atraso são fictícios. O trimestre representa a concessão em 2025. As diferenças entre trimestres não medem a evolução de uma mesma carteira.

## Dados e validação

Cada linha representa um contrato, identificado por `id`. As dimensões são `produto` e `trimestre`. O campo `saldo` registra reais inteiros e `atraso` registra dias. Não há identificador de cliente.

O gerador usa a semente 42. O SQLite impede IDs duplicados, saldos não positivos e atrasos negativos. O Python recalcula contagens e saldos para cada uma das 16 combinações de produto e trimestre e compara os resultados com as consultas SQL.

## Como reproduzir

Na raiz do repositório extraído, execute `python3 credito/executar.py`. O script recria o CSV e o painel. Abra o HTML localmente e filtre pelo trimestre de contratação.

Para consultar a base no DBeaver, execute o arquivo SQL em um banco SQLite vazio, importe o CSV na tabela `carteira` usando o cabeçalho e rode a consulta abaixo.

```sql
SELECT * FROM indicadores ORDER BY atraso_brl DESC;
```

**Power BI** — [Guia](PowerBI.md) · [Projeto PBIP](PowerBI_Credito.zip) · [7 medidas DAX](Medidas_Credito.dax)

O Power Query usa uma cópia da base. Compare as taxas sem filtros com a linha de total da tabela. A execução no Desktop está pendente.
