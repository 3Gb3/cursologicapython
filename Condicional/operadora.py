minutos = int(input("Digite a quantidade de minutos: "))
plano = 50
if minutos > 100:
    minutos_excedentes = minutos - 100
    valor_excedente = minutos_excedentes * 2
    valor_total = plano + valor_excedente
    print(f"Valor total a pagar: R$ {valor_total:.2f}")
else:
    valor_total = plano
    print(f"Valor total a pagar: R$ {valor_total:.2f}")