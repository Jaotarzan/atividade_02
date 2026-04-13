# Escrever um algoritmo para ler duas notas de um aluno e escrever na tela a palavra
# “Aprovado” se a média das duas notas for maior ou igual a 7,0. Caso a média seja
# inferior a 7,0, o programa deve ler a nota do exame e calcular a média final. Se esta
# média for maior ou igual a 5,0, o programa deve escrever “Aprovado”, caso contrário
# deve escrever “Reprovado”.

print(f"O aluno foi {"APROVADO" if (media :=( float(input("informe o valor da primeira nota: ")) + float(input("informe o valor da segunda nota: "))) / 2) >= 6 else 'APROVADO' if (media := ((float(input('Informe a nota do exame: ')) + media) / 2)) >= 5 else "REPROVADO"} MÉDIA = {media}")
