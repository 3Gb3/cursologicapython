soma = 0
while True:
    x = int(input("Digite um número (0 para sair): "))
    
    if x == 0:
        print(soma)
        break
    
    if x != 0:
        soma += x