casos = int(input("Quantos casos? "))
for i in range(casos):
    n1= int(input("Digite o numerador: "))
    n2 = int(input("Digite o denominador: "))
    if n2 == 0:
        print("Divisão impossível")
    else:
        resultado = n1 / n2
        print(f"{resultado:.2f}")