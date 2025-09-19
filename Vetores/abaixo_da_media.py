numeros = []
soma = 0
n = int(input("Digite o tamanho do vetor: "))

for i in range(n):
    valor = int(input(f"Digite o elemento {i + 1} do vetor: "))
    numeros.append(valor)
    soma += valor

media = soma / n
abaixo_media = []

for i in range(n):
    if numeros[i] < media:
        abaixo_media.append(numeros[i])

print(f"\nMédia dos valores: {media:.3f}")
print("Valores abaixo da média:")
for num in abaixo_media:
    print(num)