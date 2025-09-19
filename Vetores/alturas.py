nome = []
idade = []
altura = []

q = int(input("Quantas pessoas? "))
for i in range(q):
    nome.append(input("Nome: "))
    idade.append(int(input("Idade: ")))
    altura.append(float(input("Altura: ")))

nmenores = 0
menores = []

for i in range(q):
    if idade[i] < 16:
        nmenores += 1
        menores.append(nome[i])

porcentagem = (nmenores / q) * 100
alturamedia = sum(altura) / q

print(f"\nAltura média: {alturamedia:.2f} metros")
print(f"Pessoas com menos de 16 anos: {porcentagem:.1f}%")

if menores:
    for i in menores:
        print(f"- {i}")
else:
    print("Nenhuma pessoa com menos de 16 anos.")