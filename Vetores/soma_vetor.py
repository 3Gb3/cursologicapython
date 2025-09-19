total = []
soma = 0

n = int(input("Quantos numeros voce vai digitar? "))
for manuzinha in range(n):
    numero = int(input("Digite o numero: "))
    total.append(numero)
    soma += numero
media = soma / n
print(f"VALORES = {total}")
print(f"SOMA = {soma}")
print(f"MEDIA = {media:.2f}")