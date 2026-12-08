######################################################
 # Exercício 9 – Tratando entrada e validando o valor
###################################################### 
# Uma avaliação de jogador deve receber uma nota entre 0 e 10.
#
# Crie um programa que peça essa nota ao usuário.
#
# O programa deve:
#
# 1. tentar converter a entrada para float;
# 2. tratar um possível ValueError;
# 3. verificar se a nota está entre 0 e 10;
# 4. informar quando a nota estiver fora desse intervalo.
#
# Exemplos:
#
# Digite a nota: oito
# Valor inválido. Digite um número.
#
# Digite a nota: 15
# A nota deve estar entre 0 e 10.
#
# Digite a nota: 8.5
# Nota registrada: 8.5

valor_valido = False

while valor_valido == False: 
    try:
        nota:float = float(input("Digite a nota: \n"))

        nota_intervalo = False
        for num in range(0, 11):
            if nota == num:
                nota_intervalo = True
                valor_valido = True   

        if nota_intervalo == False:
            print("A nota deve estar entre 0 e 10.")
            valor_valido = False

    except ValueError:
        print("Valor inválido. Digite um número.")