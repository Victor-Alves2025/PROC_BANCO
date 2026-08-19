"""
Incremento 1 - branch feature/gerador-transacoes
Gera um arquivo CSV com lancamentos bancarios brutos (fora de ordem),
simulando o arquivo de entrada bruto do PROC_BANCO.
"""
import csv
import random
from datetime import date, timedelta

SAIDA = "transacoes_brutas.csv"
DATA_INICIAL = date(2026, 8, 1)
NUM_DIAS = 5
TRANSACOES_POR_DIA = 6


def gerar_transacoes():
    transacoes = []
    for i in range(NUM_DIAS):
        dia = DATA_INICIAL + timedelta(days=i)
        for _ in range(TRANSACOES_POR_DIA):
            tipo = random.choice(["Credito", "Debito"])
            valor = round(random.uniform(10, 500), 2)
            descricao = f"Lancamento {tipo.lower()} dia {dia.isoformat()}"
            transacoes.append([dia.isoformat(), tipo, f"{valor:.2f}", descricao])
    random.shuffle(transacoes)  # embaralha para simular arquivo bruto/desordenado
    return transacoes


def salvar_csv(transacoes, caminho):
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["data", "tipo", "valor", "descricao"])
        writer.writerows(transacoes)


if __name__ == "__main__":
    transacoes = gerar_transacoes()
    salvar_csv(transacoes, SAIDA)
    print(f"Arquivo '{SAIDA}' gerado com {len(transacoes)} lancamentos (desordenados).")