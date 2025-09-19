soma_idades = 0
contador = 0

while True:
    idade = int(input("Digite uma idade (número negativo para encerrar): "))

    if idade < 0:
        if contador == 0:
            print("IMPOSSIVEL CALCULAR")
        else:
            media = soma_idades / contador
            print(f"MEDIA = {media:.2f}")
        break

    soma_idades += idade
    contador += 1