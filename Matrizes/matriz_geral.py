ordem = int(input("Digite a ordem da matriz quadrada: "))
matriz = []
for i in range(ordem):
    linha = []
    for j in range(ordem):
        valor = int(input(f"Digite o valor para a matriz na posição [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

soma = 0
for i in range(ordem):
    for j in range(ordem):
        if matriz[i][j] > 0:
            soma += matriz[i][j]

print(f"A soma dos elementos positivos é: {soma}")

escolha_linha = int(input(f"Escolha uma linha para exibir (0 a {ordem - 1}): "))
linha_escolhida = matriz[escolha_linha]
print(f"Elementos da linha {escolha_linha}: {linha_escolhida}")

escolha_coluna = int(input(f"Escolha uma coluna para exibir (0 a {ordem - 1}): "))
coluna_escolhida = []
for i in range(ordem):
    coluna_escolhida.append(matriz[i][escolha_coluna])
print(f"Elementos da coluna {escolha_coluna}: {coluna_escolhida}")

diagonal_principal = []
for i in range(ordem):
    for j in range(ordem):
        if i == j:
            diagonal_principal.append(matriz[i][j])
print(f"Elementos da diagonal principal: {diagonal_principal}")

for i in range(ordem):
    for j in range(ordem):
        if matriz[i][j] < 0:
            matriz[i][j] = matriz[i][j] * matriz[i][j]
    

for printar in matriz:
    for teste in printar:
        print(teste, end=" ")
    print()