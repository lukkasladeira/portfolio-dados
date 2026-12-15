# Power BI | Crédito
[Baixar o projeto](./PowerBI_Credito.zip) · [Consultar medidas DAX](./Medidas_Credito.dax)

Extraia o ZIP inteiro no Windows. Abra `Credito.pbip` no Power BI Desktop atualizado com suporte a PBIP e PBIR. Mantenha as duas pastas ao lado do arquivo. Clique em **Atualizar** para carregar o modelo. Para obter uma cópia em PBIX, use **Salvar como**. No Mac, o painel HTML da pasta é a alternativa para consulta.

O Power Query incorpora uma cópia de `carteira.csv` em Base64. Não há credenciais nem caminhos locais. Alterações no CSV externo não atualizam a cópia. As medidas estão no modelo. O arquivo DAX é uma referência para leitura.

## Conferência sem filtros
12.000 contratos, R$ 168.204.162 de saldo e 1.050 contratos com atraso de 90 dias ou mais. Taxa por quantidade de 8,75% e por saldo de 6,79%. O saldo de R$ 11.421.631 não equivale à perda. Filtre por trimestre de contratação ou modalidade.

Dados sintéticos. Projeto gerado por código com apoio de IA. Os arquivos PBIP e PBIR foram verificados com os esquemas JSON da Microsoft. A cópia incorporada confere com o CSV. A atualização, a execução das medidas DAX e a apresentação visual no Power BI Desktop ainda não foram testadas.
