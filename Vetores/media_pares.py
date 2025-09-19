vetor = []
n = int(input("Digite o tamanho do vetor: "))
for i in range(n):
    numero = float(input(f"Digite o elemento {i + 1} do vetor: "))
    vetor.append(numero)

par = []
media = 0
quantidade = 0
for i in vetor:
    if i % 2 == 0:
        par.append(i)
        media += i
        quantidade += 1

if quantidade > 0:
    media /= quantidade
    print(f"Os números pares são: {par}")
    print(f"A média dos números pares é: {media:.1f}")
else: 
    print("Não há números pares no vetor.")