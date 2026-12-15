# Power BI | Permanência
[Baixar o projeto](./PowerBI_Permanencia.zip) · [Consultar medidas DAX](./Medidas_Permanencia.dax)

Extraia o ZIP inteiro no Windows. Abra `Permanencia.pbip` no Power BI Desktop atualizado com suporte a PBIP e PBIR. Mantenha as duas pastas ao lado do arquivo. Clique em **Atualizar** para carregar o modelo. Para obter uma cópia em PBIX, use **Salvar como**. No Mac, o painel HTML da pasta é a alternativa para consulta.

O Power Query incorpora uma cópia de `alunos.csv` em Base64. Não há credenciais nem caminhos locais. Alterações no CSV externo não atualizam a cópia. As medidas estão no modelo. O arquivo DAX é uma referência para leitura.

## Conferência sem filtros
1.000 alunos ativos na oitava aula, 75 desistências posteriores e 92,5% de permanência. O critério fixo de três ou mais faltas seleciona 100 alunos e cobre 33 das 75 saídas (44%). Filtre por idioma ou turno. A cobertura usa as saídas do recorte como denominador.

Dados sintéticos. Projeto gerado por código com apoio de IA. Os arquivos PBIP e PBIR foram verificados com os esquemas JSON da Microsoft. A cópia incorporada confere com o CSV. A atualização, a execução das medidas DAX e a apresentação visual no Power BI Desktop ainda não foram testadas.
