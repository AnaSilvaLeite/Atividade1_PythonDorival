#Desafio - Exercício 16


import math

x1 = float(input("Digite o valor de x1: "))
y1 = float(input("Digite o valor de y1: "))
x2 = float(input("Digite o valor de x2: "))
y2 = float(input("Digite o valor de y2: "))

distancia = math.dist((x1, y1), (x2, y2)) # math.dist calcula a distância euclidiana entre dois pontos

print(f"A distância é: {distancia}")