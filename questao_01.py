# Ler um valor e escrever se é positivo, negativo ou zero.
print(f"o numero: {(valor := float(input("informe o número: ")))} \n é {"positivo" if valor > 0 else "negativo" if valor < 0 else "zero"}")