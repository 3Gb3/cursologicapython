matriz = []
ordem = int(input("Digite a ordem da matriz quadrada: "))
negativos = 0
for i in range(ordem):
    linha = []
    for j in range(ordem):
        valor = int(input(f"Digite o valor para a posição [{i}][{j}]: "))
        linha.append(valor)
        if valor < 0:
            negativos += 1
    matriz.append(linha)

diagonal = []

for principal in matriz:
    if principal[i] == principal[j]:
        diagonal.append(principal[i])

print("A diagonal principal é:")
print(diagonal)
print(f"Número de elementos negativos: {negativos}")