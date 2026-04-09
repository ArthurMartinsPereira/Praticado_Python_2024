# Praticando Condicionais:
def main():
    p = float(input("Qual o seu peso? "))
    a = float(input("qual o seu tamanho? "))

    imc = cal_imc(p, a)

    if imc < 18.5:
        print("Abaixo do peso.")
    elif 18.5 <= imc < 25:
        print("Peso normal.")
    elif 25 <= imc < 30:
        print("Acima do peso.")
    else:
        print("Você está obeso.")


def cal_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc


main()
