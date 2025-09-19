altura = []
genero = []

n = int(input("Quantas pessoas você quer cadastrar? "))
for i in range(n):
    alt = float(input(f"Digite a altura da pessoa {i + 1} (em metros): "))
    gen = input(f"Digite o gênero da pessoa {i + 1} (M/F): ").strip().upper()
    altura.append(alt)
    genero.append(gen)


menor_altura = altura[0]
maior_altura = altura[0]

soma_mulheres = 0
qtd_mulheres = 0
qtd_homens = 0

for i in range(n):
    if altura[i] < menor_altura:
        menor_altura = altura[i]
    if altura[i] > maior_altura:
        maior_altura = altura[i]
    
    if genero[i] == 'F':
        soma_mulheres += altura[i]
        qtd_mulheres += 1
    elif genero[i] == 'M':
        qtd_homens += 1


if qtd_mulheres > 0:
    media_mulheres = soma_mulheres / qtd_mulheres
else:
    media_mulheres = 0

print(f"\nA menor altura é: {menor_altura:.2f} m")
print(f"A maior altura é: {maior_altura:.2f} m")
if qtd_mulheres > 0:
    print(f"A média das alturas das mulheres é: {media_mulheres:.2f} m")
else:
    print("Nenhuma mulher foi cadastrada.")
print(f"Total de homens cadastrados: {qtd_homens}")