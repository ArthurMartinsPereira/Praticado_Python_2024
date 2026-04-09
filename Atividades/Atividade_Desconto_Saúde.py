# Criar um systema que receba o valor da consulta do cliente e aplique algum desconto caso eles possuam plano de saúde:
import random


def main():
    print("=====Consultas Oferecidas Pelo Hospital=====")
    print("1- Exame de Rotina.")
    print("2- Cirurgia.")
    print("3- Parto natural ou cesárea.")
    print("4- Exame Psicológico.")
    print("5- Exame de DNA, Raio X, Ultrassom, etc.")
    op = int(input("Qual o Tipo de Consulta Realizada? "))
    desc = input("Qual o Plano de saúde(Sem/Prata/Ouro/Diamante)? ").lower().strip()
    while True:
        if op == 1:
            val = 250
            desconto(val, desc)
            break
        elif op == 2:
            val = random.randint(1200, 5000)
            desconto(val, desc)
            break
        elif op == 3:
            val = random.randint(2000, 4000)
            desconto(val, desc)
            break
        elif op == 4:
            val = random.randint(300, 500)
            desconto(val, desc)
            break
        elif op == 5:
            val = random.randint(250, 600)
            desconto(val, desc)
        else:
            print("Essa não é uma escolha válida!")
            op = int(input("Escolha uma das Consultas: "))


def desconto(val, desc):
    if desc == "prata":
        valdes = val * 0.90
        print(f"O valor com desconto é R${valdes:.2f}")
    elif desc == "ouro":
        valdes = val * 0.75
        print(f"O valor com desconto é R${valdes:.2f}")
    elif desc == "diamante":
        valdes = val * 0.60
        print(f"O valor com desconto é R${valdes:.2f}")
    else:
        valdes = val
        print(f"O valor total sem desconto é R${valdes:.2f}")


main()
