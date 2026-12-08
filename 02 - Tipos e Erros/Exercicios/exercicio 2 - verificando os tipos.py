########################################################
    # Exercício 2 – Verificando os tipos
########################################################
# Considere as variáveis:
# numero_camisa = 10
# jogador = "Raphinha"

# Utilize isinstance() para verificar:
# 1. se numero_camisa é um int;
# 2. se numero_camisa é uma str;
# 3. se jogador é uma str.
# Mostre o resultado de cada verificação na tela.

numero_camisa = 10
jogador = "Raphinha"

if isinstance(numero_camisa, int):
    print("O número da camisa é do tipo INTEIRO.")
elif isinstance(numero_camisa, str):
    print("O número da camisa é do tipo STRING.")
else:
    print("O número da camisa é diferente de INTEIRO e STRING.")

if isinstance(jogador, str): 
    print("O nome do jogador é do tipo STRING.")
else: 
    print("O nome do jogador não é do tipo STRING.")
