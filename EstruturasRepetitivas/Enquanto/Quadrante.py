while True:
    x, y = map(float, input("Digite X e Y separados por espaço: ").split())

    if x == 0 or y == 0:
        break
    elif x > 0 and y > 0:
        print("Q1")
    elif x < 0 and y > 0:
        print("Q2")
    elif x < 0 and y < 0:
        print("Q3")
    elif x > 0 and y < 0:
        print("Q4")