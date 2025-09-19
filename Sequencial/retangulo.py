base_do_retangulo = float(input('Digite a base do retangulo: '))
altura_do_retangulo = float(input('Digite a altura do retangulo: '))

area_do_retangulo = base_do_retangulo * altura_do_retangulo
perimetro_do_retangulo = (base_do_retangulo + altura_do_retangulo) * 2

# Para raiz podemos tanto utlizar o math.sqrt(numero) que precisaria dar um
# import math
# Antes de todo o codigo, como podemos utilizar a função do python em si, (numero) ** (numero)
# Onde --------------------------------------------------------------------normal------será elevado
# Dai (numero) ** 0.5 vai fazer ele pegar a raiz desse numero
# E caso queria esse numero ao quadrado é só fazer ** 2

diagonal_do_retangulo = (base_do_retangulo ** 2 + altura_do_retangulo ** 2) ** 0.5
# -----------------------Base ao quadrado ---------- altura ao quadrado --------- raiz da soma da base ao quadrado e altura ao quadrado

print(f'Area: {area_do_retangulo:.4f}')
print(f'Perimetro: {perimetro_do_retangulo:.4f}')
print(f'Diagonal: {diagonal_do_retangulo:.4f}')