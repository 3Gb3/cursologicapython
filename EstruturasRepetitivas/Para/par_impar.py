q = int(input("Quantos números você vai digitar? "))
for i in range(q):
    n = int(input("Digite um número inteiro: "))
    if n == 0:
        print("NULO")
    elif n % 2 == 0:
        if n > 0:
            print("PAR POSITIVO")
        else:
            print("PAR NEGATIVO")
    else:
        if n > 0:
            print("ÍMPAR POSITIVO")
        else:
            print("ÍMPAR NEGATIVO")