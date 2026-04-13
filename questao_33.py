# Escreva um algoritmo que leia as idades de 2 homens e 2 mulheres (considere que as
# idades dos homens serão sempre diferentes, bem como as das mulheres). Calcule e
# escreva a soma das idades do homem mais velho com a mulher mais nova, e o
# produto das idades do homem mais novo com a mulher mais velha.

idades_homens = []
idades_mulheres = []

for i in range(2):
    idade_homem = int(input(f"Informe a idade do homem {i+1}: "))
    idades_homens.append(idade_homem)

for i in range(2):
    idade_mulher = int(input(f"Informe a idade da mulher {i+1}: "))
    idades_mulheres.append(idade_mulher)

homem_velho = max(idades_homens)
mulher_nova = min(idades_mulheres)
homem_novo = min(idades_homens)
mulher_velha = max(idades_mulheres)

soma = homem_velho + mulher_nova
produto = homem_novo * mulher_velha

print(f"A soma das idades do homem mais velho com a mulher mais nova é: {soma}")
print(f"O produto das idades do homem mais novo com a mulher mais velha é: {produto}")