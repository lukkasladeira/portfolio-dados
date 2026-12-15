# Quando procurar o aluno?

[Relatório • 4 páginas](Educacao_Lucas_Ladeira.pdf) · [SQL](indicadores.sql) · [Dados simulados](alunos.csv)

Uma coordenação de idiomas consegue oferecer 100 conversas individuais. A análise compara cinco critérios de contato definidos pelas faltas nas oito primeiras aulas.

| Mínimo de faltas | Contatos | Desistências posteriores no grupo | Cobertura das 75 saídas |
|---|---:|---:|---:|
| 1 | 550 | 66 | 88% |
| 2 | 250 | 51 | 68% |
| 3 | 100 | 33 | 44% |
| 4 | 30 | 12 | 16% |
| 5 | 5 | 2 | 2,7% |

Três faltas é o critério com maior cobertura entre os cinco que respeitam o limite. Como 42 saídas ficam de fora, recomendo manter um canal aberto de apoio. A simulação não estima quantas desistências seriam evitadas.

## Reproduzir
Baixe a pasta e abra Painel_Educacao.html em um navegador. Para regenerar o painel e a base, execute `python3 gerar.py` nesta pasta com Python 3.10 ou superior. O script usa SQLite em memória, verifica os cinco cenários com contagens independentes e imprime os resultados. O PDF registra o cenário inicial.

## Dicionário e limites
Uma linha por estudante ativo ao fim da oitava aula em 2026/1. id identifica a linha. idioma e turno foram sorteados com semente 2026. faltas registra ausências nas oito primeiras aulas. evasao vale 1 para quem saiu após a oitava aula e antes do fim do módulo e 0 para quem permaneceu. Permanência não equivale a aprovação ou rematrícula.

Cobertura = saídas no grupo / total de saídas. Evasão no grupo = saídas no grupo / alunos no grupo. As quantidades por faixa de faltas foram definidas no gerador. Os recortes por turno e idioma ilustram filtros e não representam diferenças reais entre turmas.
