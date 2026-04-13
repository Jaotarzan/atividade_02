# Escrever um algoritmo para ler a quantidade de horas aula dadas por dois professores
# e o valor por hora recebido por cada um. Mostrar na tela qual dos professores tem
# salário total maior.

horas1 = float(input("Digite a quantidade de horas aula dadas pelo professor 1: "))
valor1 = float(input("Digite o valor por hora recebido pelo professor 1: "))

horas2 = float(input("Digite a quantidade de horas aula dadas pelo professor 2: "))
valor2 = float(input("Digite o valor por hora recebido pelo professor 2: "))

# Cálculo dos salários
salario1 = horas1 * valor1
salario2 = horas2 * valor2

# Comparação e exibição do resultado
if salario1 > salario2:
    print("O professor 1 tem o maior salário.")
elif salario2 > salario1:
    print("O professor 2 tem o maior salário.")
else:
    print("Os professores têm salários iguais.")