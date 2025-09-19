linhas = int(input("Digite o número de linhas: "))
colunas = int(input("Digite o número de colunas: "))
matriz = []
negativos = []
negativos2 = 0
for i in range(linhas):
    linhas = []
    for j in range(colunas):
        valor = int(input(f"Digite o valor para a posição [{i}][{j}]: "))
        linhas.append(valor)
        if valor < 0:
            negativos.append(valor)
            negativos2 += 1
    matriz.append(linhas)

if negativos2 == 0:
    print("Não há valores negativos na matriz.")
else:
    print("Valores negativos na matriz:")
    for n in negativos:
        print(n)