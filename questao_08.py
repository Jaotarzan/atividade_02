# Entrar com a idade de uma pessoa e exibir a mensagem; Maior de idade, menor de
# idade ou acima de 65 anos.

print(f"Você é {"acima de 65 anos" if idade > 65 else "Menor de idade" if idade < 18 else "Maior de idade"}" if (idade := float(input("informe a sua idade: "))) > 0 else "IDADE INVÁLIDA")
