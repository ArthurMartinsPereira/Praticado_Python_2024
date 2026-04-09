# Aprendendo o Funcionamento de Loops:

n = 0  # Se você souber quantas vezes deseja repetir, o ideal é sempre começar um loop pelo zero e incremetar para cima.

# While:
# O 'while' representa o ENQUANTO, Ex: ENQUANTO variavel_número for menor que 5 repita.
while n < 3:
    print("Meow")
    n += 1  # Em c** ou java poderia ser n++ porém em python é desse jeito.

print("-----------------------")

# For:
# O 'for' representa o PARA, Ex: PARA X em um alcance de 3 escreva 'Oi' (Seria: Repita 'Oi' três vezes)

for _ in range(3):  # A variavel é '_' só uma forma de indicar que seu nome não é importante pois ela nunca é chamada.
    print("Meow")
# for i in [0, 1, 2]:  <--- é possivel fazer dessa forma, mas é menos eficiente.
print("-----------------------")

# Outra forma:
print("meow\n" * 3, end="")  # Esse é um jeito de não usar nem o 'while' ou o 'for' pra repetir algo.

# O \n separa as linhas da repetição e ao dar um valor novo ao 'end' a ultima será vazia.
# Porém essa maneira pode ser mais dificil de se ler e menos organizada.
