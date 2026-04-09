# Criando os tijolos do mapa do Mário original.

def main():
    # print_coluna(3)
    # print_linha(4)
    print_quadrado(3)
    print_quadrado2(3)

    # def print_coluna(altura):  # Você pode alterar o funcionamento interno das funções que crie o quanto quiser.
    #   for _ in range(altura):  # As únicas coisas que não devem ser alteradas são o nome e os parâmetros.
    #      print("#")            # Isso é util para caso você deseje aprimorar ou atualizar funções que já foram feitas.

    # def print_linha(comprimento):
    #  print("?" * comprimento)


def print_quadrado(tamanho):
    # Para cada linha no quadrado.
    for i in range(tamanho):
        # Para cada linha.
        for j in range(tamanho):
            # Print o tijolo
            print("#", end="")
        print()

    print("------------")


# Outra Forma:
def print_quadrado2(tamanho):
    for i in range(tamanho):
        print("#" * tamanho)


main()
