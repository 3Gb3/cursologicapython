linhas = int(input("Digite o número de linhas: "))
colunas = int(input("Digite o número de colunas: "))
a = []
b = []

for i in range(linhas):
    linha_a = []
    for j in range(colunas):
        valor_a = int(input(f"Digite o valor para a matriz A na posição [{i}][{j}]: "))
        linha_a.append(valor_a)
    a.append(linha_a)

for i in range(linhas):
    linha_b = []
    for j in range(colunas):
        valor_b = int(input(f"Digite o valor para a matriz B na posição [{i}][{j}]: "))
        linha_b.append(valor_b)
    b.append(linha_b)

c = []
for i in range(linhas):
    linha_c = []
    for j in range(colunas):
        soma = a[i][j] + b[i][j]
        linha_c.append(soma)
    c.append(linha_c)

for c2 in c:
    print(c2, end = " ")
    print()