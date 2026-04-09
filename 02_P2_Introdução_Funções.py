# Essa prática era apenas para a introdução da função 'return':

def main():
    x = int(input("Qual é o valor de x? "))
    print("x ao quadrado é", quadrado(x))


def quadrado(n):
    return n * n  # Quando o programa ler o código ele vai usar o valor de 'x' no 'n' e retorna-lo.


main()
