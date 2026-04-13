# Escreva um algoritmo que leia 4 valores (opção, a, b, c), onde opção é um valor
# inteiro e positivo e a, b, c são quaisquer valores reais. Escreva os valores lidos da
# seguinte maneira:
# se opção = 1 Þ escreva os 3 valores a, b, c em ordem crescente
# se opção = 2 Þ escreva os 3 valores a, b, c em ordem decrescente
# se opção = 3 Þ escreva os 3 valores de forma que o maior valor entre a, b, c fica
# entre os outros 2.

valores = []

opcao = int(input("Informe a opção (1 - ordem crescente, 2 - ordem decrescente, 3 - maior valor entre os outros 2): "))
a = float(input("Informe o valor de a: "))
b = float(input("Informe o valor de b: "))
c = float(input("Informe o valor de c: "))

valores.append(a)
valores.append(b)
valores.append(c)

if opcao == 1:
    valores.sort()
elif opcao == 2:
    valores.sort(reverse=True)
elif opcao == 3:
    maior = max(valores)
    valores.remove(maior)
    valores.insert(1, maior)
    
print(valores)