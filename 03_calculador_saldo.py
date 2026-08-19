"""
Incremento 3 - branch feature/calculador-saldo
Le transacoes_ordenadas.csv e gera resumo_diario.csv

Saldo diario = Somatorio Creditos - Somatorio Debitos
"""
import csv
from collections import defaultdict

ENTRADA = "transacoes_ordenadas.csv"
SAIDA = "resumo_diario.csv"


def ler_transacoes(caminho):
    with open(caminho, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")
        return list(reader)


def calcular_resumo(transacoes):
    resumo = defaultdict(lambda: {"operacoes": 0, "creditos": 0.0, "debitos": 0.0})
    for t in transacoes:
        dia = t["data"]
        valor = float(t["valor"])
        resumo[dia]["operacoes"] += 1
        if t["tipo"] == "Credito":
            resumo[dia]["creditos"] += valor
        else:
            resumo[dia]["debitos"] += valor

    linhas = []
    for dia in sorted(resumo.keys()):
        r = resumo[dia]
        saldo = r["creditos"] - r["debitos"]
        linhas.append(
            [dia, r["operacoes"], f"{r['creditos']:.2f}", f"{r['debitos']:.2f}", f"{saldo:.2f}"]
        )
    return linhas


def salvar_csv(linhas, caminho):
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["data", "num_operacoes", "total_creditos", "total_debitos", "saldo_diario"])
        writer.writerows(linhas)


if __name__ == "__main__":
    transacoes = ler_transacoes(ENTRADA)
    resumo = calcular_resumo(transacoes)
    salvar_csv(resumo, SAIDA)
    print(f"Arquivo '{SAIDA}' gerado com resumo de {len(resumo)} dia(s).")