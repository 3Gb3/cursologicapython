precos = [5.00, 3.50, 4.80, 8.90, 7.32]
print("Bem-vindo à lanchonete!")

escolha = int(input("Escolha um produto (1-5): "))
if escolha < 1 or escolha > 5:
    print("Produto inválido. Por favor, escolha um produto entre 1 e 5.")
else:
    quantidade = int(input("Digite a quantidade: "))
    if quantidade <= 0:
        print("Quantidade inválida. Por favor, digite um número positivo.")
    else:
        total = precos[escolha - 1] * quantidade
        print(f"Você escolheu o produto {escolha} com preço R$ {precos[escolha - 1]:.2f}.")
        print(f"Quantidade: {quantidade}")
        print(f"Total a pagar: R$ {total:.2f}")