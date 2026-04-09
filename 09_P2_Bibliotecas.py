# Continuando sobre bibliotecas:

import random
# Aqui nós usamos outra função da biblioteca random, 'randint'.
number = random.randint(1, 10)  # Ela serve para nos devolver um valor aleatório em um limite de números especifico.
print(number)

# Função 'shuffle':
cartas = ["jack", "rainha", "rei"]
random.shuffle(cartas)  # A função 'shuffle' serve para embaralhar uma lista de valores de forma aleatória.
for carta in cartas:    # Como visto em uma aula passada esse loop printa um valor de cada vez até a lista acabar.
    print(carta)

