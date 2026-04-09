# Praticando Loops:

def main():
    num = get_num()  # a função main está punxando a get_num e a meow, então só é preciso chamar ela no fim do código.
    meow(num)


def get_num():
    while True:
        n = int(input("Valor de n: "))
        if n > 0:
            return n  # o 'return' serve para retornar o valor de uma função, ele quebra o loop também.
        # No caso do return ele é usado para retornar o valor, saindo do loop e da própria função logo em seguida.
        # O break te permite sair do loop mas continuar a executar o resto da função.


def meow(n):
    for _ in range(n):
        print('Meow')


main()

