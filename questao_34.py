# Existem números de 4 dígitos (entre 1000 e 9999) que obedecem à seguinte
# característica: se dividirmos o número em dois números de dois dígitos, um composto
# pela dezena e pela unidade, e outro pelo milhar e pela centena, e, ao somarmos estes
# dois novos números gerando um terceiro, o quadrado deste terceiro número é
# exatamente o número original de quatro dígitos. Por exemplo:
# 2025 -> dividindo: 20 e 25 -> somando temos 45 -> 452 = 2025.
# Escreva um programa para ler um número e verificar se ele obedece a esta
# característica.

numero = int(input("Digite um número de 4 dígitos: "))
if 1000 <= numero <= 9999:
    parte1 = numero // 100
    parte2 = numero % 100
    soma = parte1 + parte2
    quadrado = soma ** 2

    if quadrado == numero:
        print(f"O número {numero} obedece à característica.")
    else:
        print(f"O número {numero} não obedece à característica.")
else:
    print("Número inválido. Por favor, digite um número de 4 dígitos.") 
    