medida = (input("Digite a temperatura (C para Celsius, F para Fahrenheit): "))
if medida.upper() == "C":
    temperatura = float(input("Digite a temperatura em Celsius: "))
    fahrenheit = (temperatura * 9/5) + 32
    print(f"A temperatura em Fahrenheit é: {fahrenheit:.2f}°F")
elif medida.upper() == "F":
    temperatura = float(input("Digite a temperatura em Fahrenheit: "))
    celsius = (temperatura - 32) * 5/9
    print(f"A temperatura em Celsius é: {celsius:.2f}°C")