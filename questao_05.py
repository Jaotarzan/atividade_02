# Construir um algoritmo que indique se o número digitado está entre 20 e 90 ou não.

print(f"o numero: {(valor := float(input("informe o número: ")))} \n {"está entre 20 e 90" if valor > 20 and valor < 90 else "não está entre 20 e 90" }")