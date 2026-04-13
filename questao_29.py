# Faça um algoritmo para calcular o reajuste salarial de um funcionário, de acordo com
# os critérios abaixo:
# • se salário é inferior a R$ 10.000,00 deve ter um reajuste de 55%
# • se salário está entre R$ 10.000,00 (inclusive) e R$ 25.000,00 (inclusive) deve ter
# um reajuste de 20%
# • se salário é superior a R$ 25.000,00 deve ter um reajuste de 20%.

salario = float(input("Informe o salário do funcionário: "))
if salario < 10000:
    reajuste = salario * 0.55
elif salario <= 25000:
    reajuste = salario * 0.20
else:
    reajuste = salario * 0.20 
    
salario_reajustado = salario + reajuste

print(f"Salário original: R$ {salario:.2f}\nReajuste: R$ {reajuste:.2f}\nSalário reajustado: R$ {salario_reajustado:.2f}")