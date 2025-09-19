n = int(input("Digite a quantidade de números: "))
distancia = []

for i in range(n):
    numero = float(input("Digite a distância: "))
    distancia.append(numero)

maior = distancia[0]
posicao = 0

for i in range(n):
    if distancia[i] > maior:
        maior = distancia[i]
        posicao = i

print(f"Maior distância: {maior} na posição {posicao + 1}")