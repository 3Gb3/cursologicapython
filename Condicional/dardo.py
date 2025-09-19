distancia1 = float(input("Digite a distância do primeiro dardo: "))
distancia2 = float(input("Digite a distância do segundo dardo: "))
distancia3 = float(input("Digite a distância do terceiro dardo: "))

maior = distancia1
if distancia2 > maior:
    maior = distancia2
if distancia3 > maior:
    maior = distancia3

print(f"A maior distância é: {maior:.2f} metros")