#Exercício 14


a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))

a, b = b, a

print(f"Os valores invertidos ficam: {a} e {b}")