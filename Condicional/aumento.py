salario = float(input("Digite o salário do funcionário: "))

if salario <= 1000:
    percentual = 20
elif salario <= 3000:
    percentual = 15
elif salario <= 8000:
    percentual = 10
else:
    percentual = 5

novo_salario = salario * (1 + percentual / 100)

print(f"O novo salário do funcionário é: R$ {novo_salario:.2f}")
print(f"O aumento foi de: R$ {novo_salario - salario:.2f}")
print(f"O percentual de aumento foi de: {percentual:.2f}%")