preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o percentual de desconto: "))
quantidade = int(input("Digite a quantidade de produtos: "))
troco = float(input("Digite o valor que o cliente deu: "))

valor_total = preco * (1 - desconto / 100) * quantidade

if troco >= valor_total:
    print(f"Troco: R$ {troco - valor_total:.2f}")
else:
    print(f"Valor faltante: R$ {valor_total - troco:.2f}")
    print("O cliente não tem dinheiro suficiente para pagar a compra.")