contadores = [0, 0, 0]

while True:
    opcao = int(input("Digite o código (1-Álcool, 2-Gasolina, 3-Diesel, 4-Fim): "))
    
    if opcao == 4:
        break
    elif 1 <= opcao <= 3:
        contadores[opcao - 1] += 1

print("MUITO OBRIGADO")
print(f"Álcool: {contadores[0]}")
print(f"Gasolina: {contadores[1]}")
print(f"Diesel: {contadores[2]}")