# Exemplos de usos:
# Distinguindo números pares de impares:
def main():
    x = int(input("Primeiro Número: "))
    if tipo_num(x):
        print("Par.")
    else:
        print("Impar.")


def tipo_num(num):
    return True if num % 2 == 0 else False  # Também possivel utilizar apenas uma linha em vez de multiplas.
# É possivel tornar esse pedaço ainda menor: 'return num % 2 ==0' Porém isso pode dificultar o entendimento do código.


main()
