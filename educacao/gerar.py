# ============================================================
# PROJETO: ANÁLISE DE EVASÃO E PERMANÊNCIA ESCOLAR
# Autor: Lucas Ladeira
# Ferramentas: Python, SQL e SQLite
# ============================================================

# O objetivo deste projeto é analisar a relação entre a
# frequência dos alunos nas primeiras oito aulas e a evasão
# escolar, identificando oportunidades de intervenção pedagógica.


# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ------------------------------------------------------------
# Importo as bibliotecas necessárias para manipular os dados,
# criar o banco de dados e gerar o dashboard interativo.

import sqlite3
import json
import csv
import random
import os
from pathlib import Path


# 2. CONFIGURAÇÃO DO AMBIENTE
# ------------------------------------------------------------
# Defino como diretório de trabalho a pasta onde o script está
# localizado, facilitando a execução em outros computadores.

os.chdir(Path(__file__).resolve().parent)

# Utilizo uma semente fixa para garantir que os dados simulados
# sejam reproduzidos de forma consistente a cada execução.

r = random.Random(2026)


# 3. CRIAÇÃO DA BASE DE DADOS SIMULADA
# ------------------------------------------------------------
# Crio uma base com 1.000 alunos de cursos de idiomas.
#
# Para cada quantidade de faltas, estabeleço o número de alunos
# e a quantidade de desistências posteriores à oitava aula.
#
# Os dados são fictícios e foram construídos para simular
# uma associação entre frequência e evasão escolar.

distribuicao = [
    (450, 9),    # 0 faltas: 450 alunos e 9 desistências
    (300, 15),   # 1 falta: 300 alunos e 15 desistências
    (150, 18),   # 2 faltas: 150 alunos e 18 desistências
    (70, 21),    # 3 faltas: 70 alunos e 21 desistências
    (25, 10),    # 4 faltas: 25 alunos e 10 desistências
    (5, 2)       # 5 faltas: 5 alunos e 2 desistências
]

rows = []

# Distribuo os alunos entre os cursos de inglês e espanhol
# e os turnos da manhã, tarde e noite.
#
# A variável evasao recebe:
# 0 = aluno que permaneceu até o final do módulo
# 1 = aluno que desistiu após a oitava aula

for faltas, (total_alunos, desistencias) in enumerate(distribuicao):

    for i in range(total_alunos):

        idioma = r.choice(['Inglês', 'Inglês', 'Espanhol'])
        turno = r.choice(['Manhã', 'Tarde', 'Noite'])
        evasao = int(i < desistencias)

        rows.append([idioma, turno, faltas, evasao])


# 4. ORGANIZAÇÃO DOS REGISTROS
# ------------------------------------------------------------
# Embaralho os registros para evitar que a base fique ordenada
# pela quantidade de faltas ou pela situação de evasão.

r.shuffle(rows)

# Atribuo um identificador único para cada aluno, permitindo
# a identificação individual dos registros no banco de dados.

rows = [
    [i] + row
    for i, row in enumerate(rows, 1)
]


# 5. EXPORTAÇÃO DOS DADOS PARA CSV
# ------------------------------------------------------------
# Exporto a base para um arquivo CSV, permitindo sua utilização
# em outras ferramentas de análise, como Excel e Power BI.

with open(
    'alunos.csv',
    'w',
    encoding='utf8',
    newline=''
) as file:

    writer = csv.writer(file)

    writer.writerow([
        'id',
        'idioma',
        'turno',
        'faltas',
        'evasao'
    ])

    writer.writerows(rows)


# 6. CRIAÇÃO DO BANCO DE DADOS
# ------------------------------------------------------------
# Utilizo o SQLite para criar um banco de dados em memória,
# possibilitando a execução das consultas SQL sem depender
# de um servidor externo.

db = sqlite3.connect(':memory:')

# Carrego o arquivo SQL responsável pela criação da tabela
# e das views utilizadas na análise dos indicadores.

sql = Path('indicadores.sql').read_text(encoding='utf8')

db.executescript(sql)

# Realizo a inserção dos 1.000 registros na tabela alunos.

db.executemany(
    'INSERT INTO alunos VALUES (?, ?, ?, ?, ?)',
    rows
)


# 7. VALIDAÇÃO E QUALIDADE DOS DADOS
# ------------------------------------------------------------
# Comparo os resultados das consultas SQL com cálculos
# realizados diretamente em Python.
#
# Essa etapa permite identificar possíveis inconsistências
# nas regras de negócio e nos indicadores calculados.

for minimo, contatos, identificados, fora in db.execute(
    'SELECT * FROM cenarios'
):

    # Verifico se a quantidade de alunos selecionados pelo
    # critério de faltas corresponde ao resultado esperado.

    assert contatos == sum(
        aluno[3] >= minimo
        for aluno in rows
    )

    # Verifico se a quantidade de desistências identificadas
    # pelo SQL corresponde ao cálculo realizado em Python.

    assert identificados == sum(
        aluno[4]
        for aluno in rows
        if aluno[3] >= minimo
    )

    # Confirmo se o total de desistências permanece igual
    # a 75 em todos os cenários analisados.

    assert identificados + fora == 75


# 8. ANÁLISE DOS INDICADORES DE EVASÃO
# ------------------------------------------------------------
# Apresento os resultados dos diferentes critérios de contato
# para apoiar a tomada de decisão da coordenação pedagógica.
#
# Analiso quantos alunos seriam contatados e qual percentual
# das desistências posteriores estaria incluído em cada grupo.

resultado = db.execute(
    sql[sql.rindex('SELECT *'):]
).fetchall()

print(resultado)


# 9. PREPARAÇÃO DOS DADOS PARA O DASHBOARD
# ------------------------------------------------------------
# Extraio os dados agrupados por idioma, turno e quantidade
# de faltas para alimentar as visualizações interativas.

data = db.execute(
    'SELECT * FROM grupos'
).fetchall()


# 10. GERAÇÃO DO DASHBOARD INTERATIVO
# ------------------------------------------------------------
# Carrego o modelo HTML e converto os resultados das consultas
# SQL para JSON, permitindo a integração com o JavaScript.

modelo = Path('modelo.html').read_text(encoding='utf8')

painel = modelo.replace(
    '__DATA__',
    json.dumps(data)
)

# Gero o arquivo final do dashboard, permitindo que o usuário
# explore os indicadores e compare diferentes cenários de
# acompanhamento pedagógico diretamente pelo navegador.

Path('Painel_Educacao.html').write_text(
    painel,
    encoding='utf8'
)


# 11. ENCERRAMENTO DA CONEXÃO
# ------------------------------------------------------------
# Encerro a conexão com o banco de dados após a conclusão
# de todas as etapas do processamento.

db.close()

print('Dashboard gerado com sucesso!')
