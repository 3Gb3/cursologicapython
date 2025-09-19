largura_do_terreno = float(input('Digite a largura do terreno: '))
comprimento_do_terreno = float(input('Digite o comprimento do terreno: '))
preco_do_m2 = float(input('Digite o preço do m2 do terreno: '))

area_total_terreno = largura_do_terreno * comprimento_do_terreno
valor_total_do_terreno = preco_do_m2 * area_total_terreno

print(f'A area total do terreno é {area_total_terreno:.2f}')
print(f'O valor total do terreno é {valor_total_do_terreno:.2f}')