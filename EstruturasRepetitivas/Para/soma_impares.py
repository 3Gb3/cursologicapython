x = int(input("Digite o valor de X: "))
y = int(input("Digite o valor de Y: "))

if x > y:
    x, y = y, x
soma = 0
for i in range(x + 1, y):
    if i % 2 != 0:
        soma += i

print(f"Soma dos ímpares entre {x} e {y}: {soma}")