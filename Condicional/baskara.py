a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = b**2 - 4*a*c
if delta < 0:
    print("A equação não possui raízes reais.")
else:
    x1 = (-b + delta**0.5) / (2 * a)
    x2 = (-b - delta**0.5) / (2 * a)
    print(f"As raízes da equação são: x1 = {x1:.4f} e x2 = {x2:.4f}")