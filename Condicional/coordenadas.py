x = float(input("Digite a coordenada x: "))
y = float(input("Digite a coordenada y: "))

if x == 0 and y == 0:
    print("A coordenada está na origem.")
elif x == 0:
    print("A coordenada está no eixo Y.")
elif y == 0:
    print("A coordenada está no eixo X.")
else:
    if x > 0 and y > 0:
        quadrante = "primeiro"
    elif x < 0 and y > 0:
        quadrante = "segundo"
    elif x < 0 and y < 0:
        quadrante = "terceiro"
    else:
        quadrante = "quarto"
    print(f"A coordenada está no {quadrante} quadrante.")