# Um comerciante comprou um produto e quer vendê-lo com um lucro de 45% se o valor
# da compra for menor que R$ 20,00; Caso contrário, o lucro será de 30%. Entrar com o
# valor do produto e imprimir o valor da venda.

valor_compra = float(input("Informe o valor de compra do Produto: "))

if valor_compra < 20:
    valor_final = valor_compra * 1.45
    print(valor_final)
else:
    valor_final = valor_compra * 1.3
    print(valor_final)