# Lucas Ladeira | Análise de dados

Minha experiência em gestão educacional me levou a uma pergunta que orienta este portfólio. **Como escolher um indicador que ajude uma equipe a decidir onde concentrar seus esforços?**

Os dois estudos usam dados simulados. Para uma leitura rápida, abra os relatórios executivos de uma página. Para conferir os cálculos, consulte as bases, as consultas SQL e os scripts de cada pasta.

## 01 · Permanência em cursos de idiomas

Uma equipe pode fazer 100 contatos individuais entre 1.000 estudantes. O critério de três ou mais faltas alcança 33 das 75 desistências posteriores. As outras 42 mostram por que também é importante oferecer apoio aberto a todas as turmas.

[Relatório executivo](educacao/Educacao_Lucas_Ladeira.pdf) · [Método e resultados](educacao/README.md) · [SQL](educacao/indicadores.sql) · [Python](educacao/gerar.py) · [Power BI](educacao/PowerBI.md) · [DAX](educacao/Medidas_Permanencia.dax)

## 02 · Risco de crédito

Em uma carteira de 12.000 contratos, o crédito pessoal tem a maior frequência de atrasos de 90 dias ou mais (13,63%). Veículos concentra o maior saldo associado a esses atrasos (R$ 4.996.504). Uma medida orienta o dimensionamento do atendimento e a outra ajuda a monitorar a exposição financeira.

[Relatório executivo](credito/Credito_Lucas_Ladeira.pdf) · [Método e resultados](credito/README.md) · [SQL](credito/analise.sql) · [Python](credito/executar.py) · [Power BI](credito/PowerBI.md) · [DAX](credito/Medidas_Credito.dax)

## Como explorar

- **Painéis no navegador** — [Baixe o portfólio](https://github.com/lukkasladeira/portfolio-dados/archive/refs/heads/main.zip), extraia a pasta e abra [index.html](index.html) localmente no Mac ou Windows.
- **Reprodução** — Com Python 3.10 ou superior, execute os scripts conforme os guias de cada estudo. As consultas rodam em SQLite, sem pacotes externos.
- **Power BI** — Os projetos PBIP usam Power Query e medidas DAX. A estrutura dos arquivos de relatório foi conferida com os esquemas da Microsoft. A abertura, a atualização e a renderização no Power BI Desktop ainda precisam de validação no Windows.

## Autoria e dados

Projetos de minha autoria, desenvolvidos com o apoio de ferramentas de inteligência artificial. As análises utilizam dados sintéticos para simular cenários de negócio e demonstrar a aplicação prática de técnicas de análise de dados e tomada de decisão.

[Lucas Ladeira no LinkedIn](https://www.linkedin.com/in/ladeiralucas/)
