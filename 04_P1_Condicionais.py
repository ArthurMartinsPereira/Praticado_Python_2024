# Condicionais:

# O 'if, elif, else' funcionam da seguinte forma, opções sobre possiveis resultados ou escolhas são marcadas.
# e então é especificado oque ocorre caso esse resultado ou escolha ocorram.

# O 'or' representa um OU, se isso OU aquilo ocorrer faça o seguinte.
# pode ser usado em conjunto com o 'if, elif, else'.
# Apenas uma das opções precisa estar de acordo com o oque especificado para o código funicionar.

# O 'and' representa o E, se isso E isso ocorrer faça o seguinte.
# Ambas as opções precisam estar de acordo com o oque especificado para o código funcionar.


# if,else, elif.
x = float(input("Valor de x: "))
y = float(input("Valor de y: "))

if x > y:
    print("X é maior que Y.")
elif x < y:
    print("X é menor que Y.")
else:
    print("X é igual a Y.")

# or:
if x > y or y > x:
    print("Números são diferentes")
else:
    print("Números são iguais")


# and:
if x > 1 and y > 1:
    print("os dois números são maiores que 1")
else:
    print("pelo menos um dos números não é maior que 1")

