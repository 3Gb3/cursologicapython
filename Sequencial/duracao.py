quantidade_segundos_usuario = int(input('Digite a quantidade de segundos: '))

quantidade_de_horas = quantidade_segundos_usuario // 3600
segundos_restantes = quantidade_segundos_usuario % 3600
quantidade_de_minutos = segundos_restantes // 60
quantidade_de_segundos = segundos_restantes % 60

print(quantidade_de_horas)
print(quantidade_de_minutos)
print(quantidade_de_segundos)