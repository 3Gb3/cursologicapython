matriz = []
linhas = int(input("Digite o número de linhas: "))
colunas = int(input("Digite o número de colunas: "))

for i in range(linhas):
    linha = []
    print(f"Digite os {colunas} valores da linha {i + 1}:")
    for j in range(colunas):
        valor = float(input(f"Valor [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

for i in range(linhas):
    soma = 0
    for j in range(colunas):
        soma += matriz[i][j]
    print(f"Soma da linha {i + 1}: {soma:.2f}")