# O mesmo código de antes, mas agora adaptado na forma de uma função.
def main():
    x = get_int()
    print(f"x é {x}")


def get_int():
    while True:
        try:
            x = int(input("Oque é x? "))
        except ValueError:
            print("X não é um inteiro")
        else:
            # break
            return x  # O return é mais forte que o break, ele não apenas finaliza o loop mas também retorna algum valor

        # Outra opção seria retornar x mais acima no código, tornando-o mais curto.
        # try:
        # return int(input("Oque é x? "))   # não é necessário declarar uma váriavel, porem isso pode tornar o código...
        # except ValueError:                 # mais complexo e dificil de se entender dependendo da situação.
        # print("X não é um inteiro")
        #


main()
