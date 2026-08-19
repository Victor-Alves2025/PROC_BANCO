"""
Teste de Carga - branch feature/massa-testes-simetricos
Gera uma massa de dados simetrica com 4 datas (Credito == Debito em cada dia),
calcula o saldo diario para cada data e valida que o resultado seja
exatamente 0.00 nas 4 datas.
"""
import csv
from datetime import date, timedelta

ENTRADA_SIMETRICA = "transacoes_teste_simetrico.csv"
SAIDA = "resumo_teste.csv"
DATA_INICIAL = date(2026, 9, 1)
NUM_DATAS = 4
VALOR_FIXO = 100.00


def gerar_massa_simetrica():
    linhas = []
    for i in range(NUM_DATAS):
        dia = (DATA_INICIAL + timedelta(days=i)).isoformat()
        linhas.append([dia, "Credito", f"{VALOR_FIXO:.2f}", f"Teste credito {dia}"])
        linhas.append([dia, "Debito", f"{VALOR_FIXO:.2f}", f"Teste debito {dia}"])
    return linhas


def salvar_csv(linhas, caminho, cabecalho):
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(cabecalho)
        writer.writerows(linhas)


def calcular_saldo_por_dia(linhas):
    resumo = {}
    for data_, tipo, valor, _desc in linhas:
        valor = float(valor)
        resumo.setdefault(data_, 0.0)
        resumo[data_] += valor if tipo == "Credito" else -valor
    return resumo


if __name__ == "__main__":
    massa = gerar_massa_simetrica()
    salvar_csv(massa, ENTRADA_SIMETRICA, ["data", "tipo", "valor", "descricao"])

    saldos = calcular_saldo_por_dia(massa)

    linhas_resultado = []
    sucesso_total = True
    for dia, saldo in sorted(saldos.items()):
        ok = abs(saldo) < 0.001
        sucesso_total = sucesso_total and ok
        linhas_resultado.append([dia, f"{saldo:.2f}", "OK" if ok else "FALHOU"])

    salvar_csv(linhas_resultado, SAIDA, ["data", "saldo_diario", "status"])

    print("Resultado do teste automatizado com massa simetrica:")
    for linha in linhas_resultado:
        print(f"  {linha[0]}: saldo={linha[1]} -> {linha[2]}")

    if sucesso_total:
        print("\nTESTE COM SUCESSO: saldo diario igual a 0.00 nas 4 datas.")
    else:
        print("\nTESTE FALHOU: verifique a logica de calculo de saldo.")