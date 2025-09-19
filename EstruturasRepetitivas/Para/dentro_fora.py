n = int(input("Digite um número inteiro: "))

dentro = 0
fora = 0

for i in range(n):
    n2 = int(input("Digite os números inteiros: "))
    if 10 <= n2 <= 20:
        dentro += 1
    else:
        fora += 1

print(f"Números dentro do intervalo [10, 20]: {dentro}")
print(f"Números fora do intervalo [10, 20]: {fora}")    