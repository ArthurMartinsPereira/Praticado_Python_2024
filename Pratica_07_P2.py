# Continuando a printar tijolos do Mário:
# Aqui é demostrada a decomposição de um programa em componentes menores, que quando únidos atingem o objetivo final.
# Nesse caso o objetivo era printar um quadrado de #.

# Um método um pouco diferente:

def main():
    print_quadrado(3)


def print_quadrado(tamanho):
    for i in range(tamanho):
        print_linha(tamanho)


def print_linha(comprimento):
    print("#" * comprimento)


main()
