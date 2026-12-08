################################################
 # Exercício 7 – Deixando os valores explícitos
################################################
# Crie as seguintes variáveis utilizando Type Hint:
#
# * nome da seleção → texto;
# * quantidade de vitórias → número inteiro;
# * aproveitamento → número decimal;
# * seleção classificada → valor booleano.
#
# Atribua um valor para cada variável.
#
# Depois, altere propositalmente uma delas para um valor de outro tipo e observe o comportamento do Python.
#
# Com base no que aconteceu, responda:
#
# 1. O Type Hint impede que uma variável receba outro tipo de valor durante a execução? N

nome_selecao:str = "Alemanha"
qtd_vitorias:int = 5
aproveitamento:float = 7.5
classificacao:bool = True

# Converrsão
qtd_vitorias = str(qtd_vitorias)
print(type(qtd_vitorias))