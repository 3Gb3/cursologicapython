quantos = int(input("Quantos números você quer digitar? "))
soma = 0
for manu in range (quantos):
    numero = int(input("Digite um número: "))
    soma += numero
print(f"A soma dos números digitados é: {soma}")