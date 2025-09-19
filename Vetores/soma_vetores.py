a = []
b = []
n = int(input("Digite o tamanho dos vetores: "))
for i in range(n):
    a.append(int(input(f"Digite o elemento {i+1} do vetor A: ")))
for i in range(n):
    b.append(int(input(f"Digite o elemento {i+1} do vetor B: ")))

c = []
for i in range(n):
    c.append(a[i] + b[i])

print(c)