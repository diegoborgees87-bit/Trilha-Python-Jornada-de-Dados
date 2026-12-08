###############################################
 # Exercício 5 – Convertendo valores decimais
###############################################
# Crie um programa que peça ao usuário:
# 1. o nome de um jogador;
# 2. sua nota na partida.
#
# A nota pode possuir casas decimais, como 8.5.
# Converta a nota para o tipo adequado e exiba uma mensagem semelhante a:
# * Vinicius recebeu a nota 8.5.
#
# Antes de finalizar, utilize type() para verificar se a nota foi realmente convertida para o tipo esperado.

nome = input("Forneça o nome de um jogador:\n")
nota = input("Forneça uma nota para o jogador:\n")

# Conversão da nota
nota = float(nota) 
print(type(nota))

# Validar conversão
if type(nota) == float : 
    print("A nota foi convertida corretamente.")
else: 
    print ("A nota não foi corrigida para o tipo correto.")

print(f"{nome} recebeu a nota {nota}")