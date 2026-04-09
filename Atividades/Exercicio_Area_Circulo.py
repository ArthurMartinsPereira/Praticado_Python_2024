# Calcular Área Circulo:

def main():
    r = float(input("Escreva raio do circulo: "))

    area = calc_raio(r)
    print(f"A área é de: {area}")


def calc_raio(raio):
    pi = 3.14159
    area = pi * raio ** 2
    return area


main()
