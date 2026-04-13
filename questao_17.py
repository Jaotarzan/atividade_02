# Faça um algoritmo que verifique se uma letra digitada é vogal ou consoante.

vogais = "aeiou"
letra = input("Digite uma letra: ").lower()

if letra in vogais:
    print("A letra é uma vogal.")
else:
    print("A letra é uma consoante.")