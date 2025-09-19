glicose = float(input("Digite o valor da glicose: "))
if glicose <=100:
    print("Glicose Normal")
elif glicose <= 140:
    print("Glicose Elevada")
elif glicose > 140:
    print("Diabetes")