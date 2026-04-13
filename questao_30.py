# Faça um algoritmo para controle de temperatura de um forno que derrete alumínio. O
# programa deverá perguntar qual a temperatura que o alumínio deverá ser trabalhado e
# operar nas seguintes condições:
# • Se temperatura for inferior ou igual 500°C enviar uma mensagem para tela
# "Temperatura Inválida";
# • Se temperatura for menor do que 700°C enviar uma mensagem para tela
# "Aquecimento Ligado em 100%";
# • Se temperatura for menor do que 735°C enviar uma mensagem para tela
# "Aquecimento Ligado em 50%";
# • Se temperatura for maior ou igual 735°C enviar uma mensagem para tela
# "Aquecimento Desligado";
# • Se temperatura for maior do que 780°C enviar uma mensagem para tela
# "Superaquecimento";
# Os valores digitados devem ser inteiros e inferiores a 1000.

temperatura = int(input("Informe a temperatura desejada para trabalhar o alumínio (em °C): "))
if temperatura <= 500 or temperatura >= 1000:
    print("Temperatura Inválida")
elif temperatura < 700:
    print("Aquecimento Ligado em 100%")
elif temperatura < 735:
    print("Aquecimento Ligado em 50%")
elif temperatura >= 735 and temperatura <= 780:
    print("Aquecimento Desligado")
elif temperatura > 780 and temperatura < 1000:
    print("Superaquecimento") 