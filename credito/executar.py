"""Risco de crédito | Lucas Ladeira. Simulação em Python e SQLite."""

import csv
import json
import random
import sqlite3
from contextlib import closing
from pathlib import Path

PASTA = Path(__file__).resolve().parent
COLUNAS = ("id", "produto", "trimestre", "saldo", "atraso")

# 1. Defino o saldo de referência, a probabilidade inicial e o peso
# de cada produto na simulação. Esses parâmetros são fictícios.
PRODUTOS = [
    ("Pessoal", 4800, 0.14, 40),
    ("Veículos", 31000, 0.06, 25),
    ("Consignado", 10500, 0.035, 20),
    ("Reforma", 15500, 0.09, 15),
]


def gerar_carteira():
    """Simulo 12 mil contratos com uma semente fixa para reproduzir o estudo."""
    sorteio = random.Random(42)
    pesos = [produto[3] for produto in PRODUTOS]
    for contrato in range(1, 12001):
        produto, valor, risco, _ = sorteio.choices(PRODUTOS, pesos)[0]
        trimestre = sorteio.randint(1, 4)
        saldo = int(valor * sorteio.uniform(0.35, 1.65))

        # Vario a probabilidade por trimestre de concessão para ilustrar
        # a comparação entre grupos em uma única data de referência.
        if sorteio.random() < risco * (1.2 - 0.08 * trimestre):
            atraso = sorteio.randint(90, 180)
        else:
            atraso = sorteio.choice([0, 0, 0, 0, sorteio.randint(1, 89)])
        yield contrato, produto, f"{trimestre}T25", saldo, atraso


def validar(linhas, resumo):
    """2. Recalculo cada grupo em Python e confiro o resultado do SQL."""
    if len(resumo) != 16:
        raise ValueError("Esperava quatro produtos em cada um dos quatro trimestres.")
    for trimestre, produto, *totais in resumo:
        grupo = [r for r in linhas if r[1:3] == (produto, trimestre)]
        casos = [r for r in grupo if r[4] >= 90]
        esperado = [
            len(grupo), len(casos),
            sum(r[3] for r in grupo), sum(r[3] for r in casos),
        ]
        if totais != esperado:
            raise ValueError(f"Divergência em {produto}, {trimestre}")


def main():
    # 3. Crio a tabela e as visões em memória. O banco dura só esta execução.
    linhas = list(gerar_carteira())
    with closing(sqlite3.connect(":memory:")) as banco:
        banco.executescript((PASTA / "analise.sql").read_text(encoding="utf8"))
        banco.executemany("INSERT INTO carteira VALUES (?, ?, ?, ?, ?)", linhas)
        resumo = banco.execute(
            "SELECT * FROM resumo ORDER BY trimestre, produto"
        ).fetchall()
        validar(linhas, resumo)
        consulta = banco.execute("SELECT * FROM indicadores ORDER BY atraso_brl DESC")
        print(*(coluna[0] for coluna in consulta.description), sep=" | ")
        for registro in consulta:
            print(*registro, sep=" | ")

    # 4. Exporto a base e incorporo os totais validados ao painel offline.
    modelo = (PASTA / "modelo.html").read_text(encoding="utf8")
    if modelo.count("__DADOS__") != 1:
        raise ValueError("Confira o marcador de dados no modelo HTML.")
    with (PASTA / "carteira.csv").open("w", newline="", encoding="utf8") as arquivo:
        tabela = csv.writer(arquivo)
        tabela.writerow(COLUNAS)
        tabela.writerows(linhas)
    painel = modelo.replace("__DADOS__", json.dumps(resumo))
    (PASTA / "Painel.html").write_text(painel, encoding="utf8")


if __name__ == "__main__":
    main()
