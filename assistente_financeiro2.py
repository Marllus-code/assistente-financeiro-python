nome = input("Qual seu nome?")

renda = float(input("Qual sua renda mensal:"))
gastos = float (input("Digite seus gastos mensais:"))

lazer = float(input("Quanto você gasta com lazer?"))
contas = float(input("Quanto você gasta com contas?"))

saldo = renda - gastos

print("\n--- Resultado ---")
print(nome + ", seu saldo é:", saldo)

# Análise do saldo

if saldo > 1000:
    print("Excelente controle financeiro 🟢")
elif saldo > 0:
    print("Você está no lucro 👍")    
else:
    print("Você está no prejuízo ⚠️")    

# Análise de gastos

if lazer > contas:
    print("Seu maior gasto é com lazer 🎮")   
elif contas > lazer:
    print("Seu maior gastos é com contas 🏠")    
else:
    print("Seus gastos estão equilibrados ⚖️")    


