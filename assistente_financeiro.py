renda = float(input("Digite sua renda mensal: "))
gastos = float(input("Digite seus gastos mensais: "))

saldo = renda - gastos

print("Seu saldo é:", saldo)

if saldo > 0:
    print("Você está no lucro 👍")

else:
    print("Você está no prejuízo ⚠️")