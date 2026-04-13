# Ler o nome de 2 times e o número de gols marcados na partida. Escrever o nome do
# vencedor. Caso não haja vencedor deverá ser impressa a palavra EMPATE.

time1 = input("Informe o noem do time 1: ")
gols1 = int(input("Informe a quantidade de gols do time 1: "))

time2 = input("Informe o noem do time 2: ")
gols2 = int(input("Informe a quantidade de gols do time 2: "))

# Comparação e exibição do resultado
if gols1 > gols2:
    print(f"O time {time1} ganhou")
elif gols2 > gols1:
    print(f"O time {time2} ganhou")
else:
    print("EMPATE")