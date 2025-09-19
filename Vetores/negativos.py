positivo = []
negativo = []
q = int(input("Digite a quantidade de números: "))
for i in range(q):
    n = float(input("Digite um número: "))
    if n < 0:
        negativo.append(n)
    else:
        positivo.append(n)
print(negativo)