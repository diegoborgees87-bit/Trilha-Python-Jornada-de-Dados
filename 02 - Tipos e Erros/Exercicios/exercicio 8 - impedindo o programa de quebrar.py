##################################################
 # Exercício 8 – Impedindo o programa de quebrar
##################################################
# Crie um programa que pergunte a idade do usuário:
#
# Converta a resposta para int.
#
# Use try/except para impedir que o programa seja encerrado caso alguém digite algo como: vinte
#
# Se a conversão funcionar, mostre:
#
# 1. Idade registrada com sucesso.
# 2. Se ocorrer um ValueError, mostre:
# 3. Digite a idade utilizando apenas números.

valor_valido = False

while valor_valido == False:
    try:
        idade:int = input("Informe a sua idade? \n")
        idade = int(idade)

        print("Idade registrada com sucesso!")
        valor_valido = True
    except ValueError:
        print("Digite a idade utilizando apenas números.")