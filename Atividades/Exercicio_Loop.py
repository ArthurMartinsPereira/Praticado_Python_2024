# Loop:
def main():
    num = int(input("Esceva um número inteiro: "))
    while num > 0:
        print(f"{num}")
        num -= 1

    if num <= 0:
        print("contagem encerrada!")
    else:
        return 0


main()


