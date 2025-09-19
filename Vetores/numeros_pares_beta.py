q = int(input("Quantos números? "))
numeros = []
pares = []
contagem_pares = 0

for _ in range(q):
    n = int(input("Número: "))
    numeros.append(n)
    if n % 2 == 0:
        pares.append(n)
        contagem_pares += 1  # conta manualmente os pares

print("\nNúmeros pares digitados:")
for p in pares:
    print(p)

print(f"Quantidade de números pares: {contagem_pares}")