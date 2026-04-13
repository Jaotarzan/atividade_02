# Ler 2 valores (considere que não serão lidos valores iguais) e escrever o maior deles.

valor1 = float(input("Informe o primeiro valor: "))
valor2 = float(input("Informe o segundo valor: "))


if valor1 > valor2:
    print(f"{valor1} é maior")
else:
    print(f"{valor2} é maior")
