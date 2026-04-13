# Entrar com o ano de nascimento de uma pessoa e imprimir a idade dela. Verificar se o
# ano digitado é válido.

print(f"Você tem {__import__('datetime').date.today().year - ano} anos" if (ano := int(input("Informe o ano de Seu nascimento: "))) < __import__('datetime').date.today().year and ano > 1900 else f"ano INVÁLIDO")