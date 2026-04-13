#Faça um algoritmo que permita a entrada de um valor de 0 a 4. Em seguida, leia dois
# valores. Calcular e imprimir:
# • Se valor digitado for 0, calcular e exibir a soma dos números
# • Se valor digitado for 1, calcular e exibir a subtração dos números
# • Se valor digitado for 2, calcular e exibir a multiplicação dos números
# • Se valor digitado for 3, calcular e exibir a divisão dos números
# • Se valor digitado for 4, calcular e exibir a média dos números
# • Diferente de 0,1,2,3 ou 4, exibir a mensagem “Valor errado. Programa encerrado sem
# cálculos”

opcao = int(input("Digite um valor de 0 a 4: "))
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: ")) 

if opcao == 0:
    resultado = num1 + num2
    print(f"A soma dos números é: {resultado}")
elif opcao == 1:
    resultado = num1 - num2
    print(f"A subtração dos números é: {resultado}")
elif opcao == 2:
    resultado = num1 * num2
    print(f"A multiplicação dos números é: {resultado}")
elif opcao == 3:
    resultado = num1 / num2
    print(f"A divisão dos números é: {resultado}")
elif opcao == 4:
    resultado = (num1 + num2) / 2
    print(f"A média dos números é: {resultado}")
else:
    print("Valor errado. Programa encerrado sem cálculos.")
    