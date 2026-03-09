#Exercício 15


nota1 = float(input("Digite o primeiro valor: "))
nota2 = float(input("Digite o segundo valor: "))
nota3 = float(input("Digite o terceiro valor: "))

peso1 = nota1 * 2
peso2 = nota2 * 3
peso3 = nota3 * 5

pesosTotal = (peso1 + peso2 + peso3) / (2 + 3 +5)

print(f"A média ponderada dos valores inseridos é: {pesosTotal}")