# Permanência escolar | Quando procurar o aluno?

[Relatório executivo em PDF](Educacao_Lucas_Ladeira.pdf) · [Base CSV](alunos.csv) · [SQL](indicadores.sql) · [Python](gerar.py) · [Painel HTML](Painel_Educacao.html)

## Decisão pedagógica

Uma escola de idiomas pode oferecer 100 conversas individuais após a oitava aula. Comparei cinco critérios de contato entre **1.000 estudantes ativos nesse momento**. Até o fim do módulo, 925 permaneceram e 75 desistiram. Permanência aqui significa chegar ao fim do módulo, independentemente de aprovação ou rematrícula.

## Comparação dos critérios

| Mínimo de faltas | Contatos | Saídas no grupo | Evasão no grupo | Cobertura |
|---:|---:|---:|---:|---:|
| 1 | 550 | 66 | 12,0% | 88,0% |
| 2 | 250 | 51 | 20,4% | 68,0% |
| **3** | **100** | **33** | **33,0%** | **44,0%** |
| 4 | 30 | 12 | 40,0% | 16,0% |
| 5 | 5 | 2 | 40,0% | 2,7% |

A **evasão no grupo** divide as saídas pelos contatos propostos. A **cobertura** divide essas saídas pelas 75 desistências da base. Os critérios se sobrepõem.

Três dos cinco critérios respeitam a capacidade da equipe. Entre eles, o limite de três faltas oferece a maior cobertura. Reduzir o limite para duas faltas acrescentaria 150 contatos e incluiria 18 saídas adicionais.

## Recomendação e limites

Testar o contato individual a partir de três faltas e manter um canal aberto para todas as turmas. A regra deixa 42 desistências fora da lista. Para estimar o efeito do contato, seria preciso comparar a permanência com um grupo semelhante que recebe o apoio habitual.

Os dados são sintéticos. O gerador fixa a distribuição de faltas e saídas, excluindo quem saiu antes do fim da oitava aula. As diferenças entre turnos e idiomas resultam de sorteio.

## Dados e validação

Cada linha identifica um estudante por `id`. As colunas `idioma` e `turno` usam a semente 2026. A coluna `faltas` conta ausências nas oito primeiras aulas. Em `evasao`, 1 representa saída posterior e 0 representa permanência.

O SQLite restringe faltas ao intervalo de 0 a 8 e evasão aos valores 0 e 1. A consulta cruza os grupos com os cinco limites. O Python recalcula as contagens de cada cenário e confere o total de 75 saídas.

## Como reproduzir

Na raiz do repositório extraído, execute `python3 educacao/gerar.py`. O script recria o CSV e o painel a partir da simulação. Abra o HTML no navegador e varie idioma, turno e limite de faltas.

**Power BI** — [Guia](PowerBI.md) · [Projeto PBIP](PowerBI_Permanencia.zip) · [8 medidas DAX](Medidas_Permanencia.dax)

O modelo usa uma cópia dos dados no Power Query e o limite fixo de três faltas. Sem filtros, confira 92,5% de permanência, 100 contatos e 44% de cobertura. A execução no Desktop está pendente.
