import csv, os

# FGTS: 8% do salario por mes, juros 3%/ano + TR ~0,5%/ano, capitalizados mensalmente
# juros mensal = (1+0.03)^(1/12)-1 + TR/12 ~= 0.0025 + 0.0004 = 0.0029
juros_mensal = (1.03)**(1/12) - 1 + 0.005/12

def fgts_acumulado(salario, meses):
    saldo = 0.0
    for m in range(1, meses+1):
        deposito = salario * 0.08
        saldo = saldo * (1 + juros_mensal) + deposito
    return saldo

# CSV principal: saldo por salario x meses
os.makedirs("dados", exist_ok=True)
salarios = list(range(1500, 15001, 500))
meses_list = [6, 12, 24, 36, 48, 60]
with open("dados/fgts-2026.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["salario_bruto", "meses_trabalhados", "fgts_acumulado", "depositos_totais", "juros_acumulados"])
    for s in salarios:
        for m in meses_list:
            acum = fgts_acumulado(s, m)
            dep = s * 0.08 * m
            w.writerow([s, m, round(acum, 2), round(dep, 2), round(acum - dep, 2)])

# CSV mensal detalhado para salario de referencia R$ 3.000 (12 meses)
with open("dados/fgts-mensal-3000.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["mes", "salario_bruto", "deposito_8pct", "saldo_acumulado"])
    saldo = 0.0
    for m in range(1, 13):
        dep = 3000 * 0.08
        saldo = saldo * (1 + juros_mensal) + dep
        w.writerow([m, 3000, round(dep, 2), round(saldo, 2)])

print("juros_mensal", round(juros_mensal*100, 4))
print("exemplo 3000 x 12:", round(fgts_acumulado(3000, 12), 2))
print("exemplo 5000 x 60:", round(fgts_acumulado(5000, 60), 2))
