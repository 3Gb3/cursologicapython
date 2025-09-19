senha = 2002

while True:
    tentativa = int(input("Digite a senha: "))
    
    if tentativa == senha:
        print("Acesso Permitido")
        break
    else:
        print("Senha Invalida")