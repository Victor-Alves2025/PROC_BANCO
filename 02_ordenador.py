"""
Incremento 2 - branch feature/ordenador-transacoes
Le transacoes_brutas.csv e gera transacoes_ordenadas.csv

Regra de negocio adotada:
  1) ordenar por data (crescente)
  2) dentro do mesmo dia, Creditos antes de Debitos
  3) dentro do mesmo tipo, por valor decrescente
"""
import csv

ENTRADA = "transacoes_brutas.csv"
SAIDA = "transacoes_ordenadas.csv"


def ler_transacoes(caminho):
    with open(caminho, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")
        return list(reader)


def ordenar_transacoes(transacoes):
    def chave(t):
        tipo_peso = 0 if t["tipo"] == "Credito" else 1
        return (t["data"], tipo_peso, -float(t["valor"]))
    return sorted(transacoes, key=chave)


def salvar_csv(transacoes, caminho):
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["data", "tipo", "valor", "descricao"], delimiter=";"
        )
        writer.writeheader()
        writer.writerows(transacoes)


if __name__ == "__main__":
    brutas = ler_transacoes(ENTRADA)
    ordenadas = ordenar_transacoes(brutas)
    salvar_csv(ordenadas, SAIDA)
    print(f"Arquivo '{SAIDA}' gerado com {len(ordenadas)} lancamentos ordenados.")