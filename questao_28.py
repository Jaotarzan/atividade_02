# Uma empresa decidiu conceder um aumento de salário a seus funcionários de acordo
# com a tabela:

# em R$ Índice de
# Aumento
# salário £ 400.00 15%
# 400.00 < salário £ 700.00 12%
# 700.00 < salário £ 1000.00 10%
# 1000.00 < salário £ 1500.00 7%
# 1500.00 < salário £ 2000.00 4%
# salário > 2000.00 sem aumento

# Faça um algoritmo que leia o salário atual de um funcionário e escreva o índice de
# aumento e o valor do salário corrigido.

salario_atual = float(input("Informe o salário atual do funcionário: "))
if salario_atual <= 400:
    indice_aumento = "15%"
    aumento = salario_atual * 0.15
elif salario_atual <= 700:
    indice_aumento = "12%"
    aumento = salario_atual * 0.12
elif salario_atual <= 1000:
    indice_aumento = "10%"
    aumento = salario_atual * 0.10
elif salario_atual <= 1500:
    indice_aumento = "7%"
    aumento = salario_atual * 0.07
elif salario_atual <= 2000:
    indice_aumento = "4%"
    aumento = salario_atual * 0.04
else:
    indice_aumento = "0%"
    aumento = 0

salario_corrigido = salario_atual + aumento

print(f"Índice de aumento: {indice_aumento}\nAumento: R$ {aumento:.2f}\nSalário corrigido: R$ {salario_corrigido:.2f}")