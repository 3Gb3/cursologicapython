casos = int(input("Quantos casos de teste serao digitados? "))
for i in range(casos):
    n1, n2, n3 = map(float, input("Digite três números (separados por espaço): ").split())
    media = (n1 * 2 + n2 * 3 + n3 * 5) / 10
    print(f"Média ponderada: {media:.1f}")