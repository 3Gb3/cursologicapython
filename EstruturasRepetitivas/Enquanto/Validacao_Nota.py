while True:
    nota1 = float(input("Digite a primeira nota: "))

    if 0 <= nota1 <= 10:
        break
    else:
        print("Nota inválida")


while True:
    nota2 = float(input("Digite a segunda nota: "))

    if 0 <= nota2 <= 10:
        break
    else:
        print("Nota inválida")

media = (nota1 + nota2) / 2
print(f"MÉDIA = {media:.2f}")