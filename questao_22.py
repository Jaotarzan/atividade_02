# Ler 3 valores (considere que não serão informados valores iguais) e escrevê-los em
# ordem crescente.

# Ler 3 valores (considere que não serão informados valores iguais) e escrever a soma
# dos 2 maiores.

valores = []

valor1 = float(input("Informe o primeiro valor: "))
valor2 = float(input("Informe o segundo valor: "))
valor3 = float(input("Informe o terceiro valor: "))

valores.append(valor1)
valores.append(valor2)
valores.append(valor3)
valores.sort()

print(valores)