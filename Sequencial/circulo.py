import math
# Para conseguir o valor de PI, sem ser digitado manualmente, utilizamos o import Math
# Pois ele oferece uma precisão do número do PI muito melhor doq as manuais que escrevemos

pi = math.pi
raio = float(input("Digite o valor do raio do circulo: "))
area = pi * raio ** 2

print(f"AREA = {area:.3f}")