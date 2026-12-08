##########################################
 # Exercício 4 – Trabalhando com input()
##########################################
# Crie um programa que pergunte ao usuário quantos gols uma seleção marcou em uma partida.
#
# Depois:
# 1. descubra o tipo do valor recebido diretamente pelo input();
# 2. converta esse valor para int;
# 3. mostre novamente o tipo depois da conversão;
# 4. calcule quantos gols a seleção teria caso marcasse mais um.
#
# Exemplo de entrada:
#
# * Quantos gols a seleção marcou? 2
# * Resultado esperado ao final:
# * Com mais um gol, a seleção teria 3 gols.

gols_marcados = input("Quantos gols o Brasil marcou na partida?")
print(f"Valor informado é do tipo: {type(gols_marcados)}")

# Conversão
gols_marcados = int(gols_marcados)
print(f"Valor convertido agora é do tipo: {type(gols_marcados)}")

# Com + 1 Gol
print(f"Com mais um gol a seleção teria marcado: {gols_marcados + 1} Gols")