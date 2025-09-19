numeros = []
n = int(input("Quantos números você quer inserir? "))
for i in range (n):
    numero = int(input(f"Digite o número {i + 1}: "))
    numeros.append(numero)

print("Os números da array são:")
for n2 in numeros:
    print(n2)