ordem = int(input("Digite a ordem da matriz quadrada: "))
matriz = []
for i in range(ordem):
    linha = []
    for j in range(ordem):
        valor = int(input(f"Digite o valor para a posição [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

print("Maior elemento de cada linha:")

for i in range(ordem):
    maior = matriz[i][0]  
    for j in range(1, ordem):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
    print(f"Linha {i + 1}: {maior}")