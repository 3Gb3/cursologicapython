while True:
    x = int(input("Digite um número (0 para sair): "))
    
    if x == 0:
        break

    if x % 2 != 0:
        x += 1  

    soma = 0
    contador = 0
    while contador < 5:
        soma += x
        x += 2  
        contador += 1

    print(soma)