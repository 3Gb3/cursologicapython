nomes = []
nota1 = []
nota2 = []
n = int(input("Quantos alunos você quer cadastrar? "))
for i in range(n):
    nome = input(f"Digite o nome do aluno {i + 1}: ")
    n1 = float(input(f"Digite a nota 1 do aluno {i + 1}: "))
    n2 = float(input(f"Digite a nota 2 do aluno {i + 1}: "))    
    nomes.append(nome)
    nota1.append(n1)
    nota2.append(n2)

aprovados = []
for i in range(n):
    media = (nota1[i] + nota2[i]) / 2
    if media >= 6:
        aprovados.append(nomes[i])
print("Alunos aprovados:")

for aluno in aprovados:
    print(aluno)