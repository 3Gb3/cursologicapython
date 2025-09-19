testes = int(input("Quantos testes? "))
coelhos = 0
sapos = 0
ratos = 0
total = 0
for i in range(testes):
    quantidade = int(input("Digite a quantidade: "))
    tipo = input("Digite o tipo (C para coelho, S para sapo, R para rato): ").strip().upper()
    if tipo == 'C':
        coelhos += quantidade
    elif tipo == 'S':
        sapos += quantidade
    elif tipo == 'R':
        ratos += quantidade
    total += quantidade
porcentagem_coelhos = (coelhos / total) * 100 if total > 0 else 0
porcentagem_sapos = (sapos / total) * 100 if total > 0 else 0
porcentagem_ratos = (ratos / total) * 100 if total > 0 else 0

print(f"Total de animais: {total}")
print(f"Total de coelhos: {coelhos}")
print(f"Total de sapos: {sapos}")
print(f"Total de ratos: {ratos}")
print(f"Percentual de coelhos: {porcentagem_coelhos:.2f} %")
print(f"Percentual de sapos: {porcentagem_sapos:.2f} %")
print(f"Percentual de ratos: {porcentagem_ratos:.2f} %")