ordem = int(input("Digite a ordem da matriz quadrada: "))
matriz = []
for i in range(ordem):
    linha = []
    for j in range(ordem):
        valor = int(input(f"Digite o valor para a matriz na posição [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

acima_diagonal = []
for i in range(ordem):
    linha_acima = []
    for j in range(ordem):
        if j > i:  
            linha_acima.append(matriz[i][j])
    acima_diagonal.append(linha_acima)

soma = 0
for linha in acima_diagonal:
    for valor in linha:
        soma += valor
print(f"A soma dos termos acima da diagonal principal é: {soma}")