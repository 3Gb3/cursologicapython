primeiro = int(input("Digite o primeiro número: "))
segundo = int(input("Digite o segundo número: "))
terceiro = int(input("Digite o terceiro número: "))

menor = primeiro

if segundo < menor:
    menor = segundo

if terceiro < menor:
    menor = terceiro

print(f"O menor número é: {menor}")