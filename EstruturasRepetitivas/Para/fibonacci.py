n = int(input("Quantos termos da sequência você quer ver? "))

a = 0
b = 1

print("Sequência de Fibonacci:")
for i in range(n):
    print(a, end=' ')
    proximo = a + b
    a = b
    b = proximo