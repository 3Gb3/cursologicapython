nomes = []
idades = []

n = int(input("Quantas pessoas você quer cadastrar? "))
for i in range(n):
    nome = input(f"Digite o nome da pessoa {i + 1}: ")
    idade = int(input(f"Digite a idade da pessoa {i + 1}: "))    
    nomes.append(nome)
    idades.append(idade)

mais_velho = idades[0]
for i in range(n):
    if idades[i] > mais_velho:
        mais_velho = idades[i]
mais_velhos = []

for i in range(n):
    if idades[i] == mais_velho:
        mais_velhos.append(nomes[i])

print(f"A maior idade é {mais_velho} anos.")
print("Pessoa(s) mais velha(s):")
for nome in mais_velhos:
    print(f"- {nome}")