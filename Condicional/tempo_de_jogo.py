hora_inicial = int(input("Digite a hora inicial do jogo: "))
hora_final = int(input("Digite a hora final do jogo: "))
if hora_inicial < 0 or hora_inicial > 23 or hora_final < 0 or hora_final > 23:
    print("Hora inválida. As horas devem estar entre 0 e 23.")
else:
    if hora_inicial < hora_final:
        duracao = hora_final - hora_inicial
    elif hora_inicial > hora_final:
        duracao = 24 - (hora_inicial - hora_final)
    else:
        duracao = 24

print(f"A duração do jogo foi de {duracao} horas.")