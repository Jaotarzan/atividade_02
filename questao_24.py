# Escrever um algoritmo para ler dois valores e uma das seguintes operações a serem
# executadas (codificadas da seguinte forma: 1 – Adição, 2 – Subtração, 3 – Multiplicação
# e 4 – Divisão). Calcular e escrever o resultado dessa operação sobre os dois valores
# lidos.

valor1 = float(input("Informe o primeiro valor: "))
valor2 = float(input("Informe o segundo valor: "))
operacao = int(input("Informe a operação (1 - Adição, 2 - Subtração, 3 - Multiplicação, 4 - Divisão): "))

if operacao == 1:
    resultado = valor1 + valor2
elif operacao == 2:
    resultado = valor1 - valor2
elif operacao == 3:
    resultado = valor1 * valor2
elif operacao == 4:
    resultado = valor1 / valor2

print(f"O resultado da operação é: {resultado}")