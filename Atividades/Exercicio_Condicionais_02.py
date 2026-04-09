def main():
    valores = []
    for _ in range(3):
        x = float(input("Digite um número: "))
        valores.append(x)

    resultados = def_mult(valores[0], valores[1], valores[2])

    if resultados > 10:
        print("Multiplicação é maior que 10")
    elif resultados == 10:
        print("Multiplicação é igual a 10")
    else:
        print("Multiplicação é menor que 10")


def def_mult(v1, v2, v3):
    resul = v1 * v2 * v3
    print(resul)
    return resul


main()
