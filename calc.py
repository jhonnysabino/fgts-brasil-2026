#!/usr/bin/env python3
"""Calcula o saldo de FGTS acumulado para um salario e numero de meses."""
import sys

def fgts_acumulado(salario, meses, juros_anual=0.03, tr_anual=0.005):
    juros_mensal = (1 + juros_anual) ** (1/12) - 1 + tr_anual / 12
    saldo = 0.0
    for _ in range(meses):
        saldo = saldo * (1 + juros_mensal) + salario * 0.08
    return saldo

if __name__ == "__main__":
    salario = float(sys.argv[1]) if len(sys.argv) > 1 else 3000.0
    meses = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    acum = fgts_acumulado(salario, meses)
    depositos = salario * 0.08 * meses
    print(f"Salario bruto: R$ {salario:,.2f}")
    print(f"Meses trabalhados: {meses}")
    print(f"Depositos (8%): R$ {depositos:,.2f}")
    print(f"Juros (3%/a.a. + TR): R$ {acum - depositos:,.2f}")
    print(f"FGTS acumulado: R$ {acum:,.2f}")
