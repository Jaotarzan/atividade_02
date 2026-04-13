# Escrever um algoritmo que leia valores inteiros em duas variáveis distintas e se o resto
# da divisão da primeira pela segunda for 1 mostre a soma dessas variáveis mais o resto
# da divisão; se for 2 escreva se o primeiro e o segundo valor são pares ou ímpares; se
# for igual a 3 multiplique a soma dos valores lidos pelo primeiro; se for igual a 4 divida
# a soma dos números lidos pelo segundo, se este for diferente de zero. Em qualquer
# outra situação mostre o quadrado dos números lidos.


num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))

if num2 == 0:
    print("Não é possível fazer divisão por zero.")
else:
    resto = num1 % num2

    if resto == 1:
        resultado = num1 + num2 + resto
        print(f"A soma dos números mais o resto da divisão é: {resultado}")

    elif resto == 2:
        if num1 % 2 == 0:
            print(f"O primeiro número {num1} é par.")
        else:
            print(f"O primeiro número {num1} é ímpar.")

        if num2 % 2 == 0:
            print(f"O segundo número {num2} é par.")
        else:
            print(f"O segundo número {num2} é ímpar.")

    elif resto == 3:
        resultado = (num1 + num2) * num1
        print(f"A multiplicação da soma dos números pelo primeiro número é: {resultado}")

    elif resto == 4:
        resultado = (num1 + num2) / num2
        print(f"A divisão da soma dos números pelo segundo número é: {resultado}")

    else:
        resultado1 = num1 ** 2
        resultado2 = num2 ** 2
        print(f"O quadrado do primeiro número é: {resultado1}")
        print(f"O quadrado do segundo número é: {resultado2}")
    
    
