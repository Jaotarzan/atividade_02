# Ler 2 valores (considere que não serão lidos valores iguais) e escrevê-los em ordem
# crescente.

valores = []

valor1 = float(input("Informe o primeiro valor: "))
valor2 = float(input("Informe o segundo valor: "))

valores.append(valor1)
valores.append(valor2)
valores.sort()
print(valores)
