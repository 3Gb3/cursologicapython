produto = []
compra = []
venda = []
n = int(input("Digite o número de produtos: "))
for i in range(n):
    print(f"Produto {[i + 1]}")
    produto.append(input("Nome do produto: "))
    compra.append(float(input("Preço de compra: ")))
    venda.append(float(input("Preço de venda: ")))

menos10 = []
entre10_20 = []
mais20 = []
perdendo = []
compra_total = 0
venda_total = 0
lucro_total = 0

for i in range(n):
    compra_total += compra[i]
    venda_total += venda[i]
    lucro_total += (venda[i] - compra[i])

for i in range(n):
    if venda[i] < compra[i]:
        perdendo.append(produto[i])
    elif venda[i] >= compra[i]:
        preco = venda[i] - compra[i]
        porcentagem = (preco / compra[i]) * 100
        if porcentagem < 10:
            menos10.append(produto[i])
        elif 10 <= porcentagem <= 20:
            entre10_20.append(produto[i])
        else:
            mais20.append(produto[i])

print("\nProdutos com lucro menor que 10%:")
for produto in menos10:
    print(produto)
print("\nProdutos com lucro entre 10% e 20%:")
for produto in entre10_20:
    print(produto)
print("\nProdutos com lucro maior que 20%:")
for produto in mais20:
    print(produto)
print("\nProdutos com prejuízo:")
for produto in perdendo:
    print(produto)
print(f"Total de compra: R$ {compra_total:.2f}")
print(f"Total de venda: R$ {venda_total:.2f}")
print(f"Total de lucro: R$ {lucro_total:.2f}")