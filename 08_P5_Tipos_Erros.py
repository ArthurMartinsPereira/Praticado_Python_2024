# Mais formas de diminuir o código

def main():
    x = get_int()
    print(f"x é {x}")


# é possivel utilizar a palavra chave 'pass' se você quiser apenas detectar o erro e repetir o loop.
# assim não é necessário adicionar nenhuma mensagem extra.
def get_int():
    while True:
        try:
            return int(input("Oque é x? "))  # retornamos o valor diretamente, sem precisar de uma variável.
        except ValueError:
            pass


# Outra forma de se organizar o código:
def main2():
    y = get_int2("Oque é y? ")  # Aqui nós passamos uma mensagem para o get_int2.
    print(f"y é {y}")


def get_int2(prompt):  # aqui o parametro prompt vai ser vir para receber a mensagem.
    while True:
        try:
            return int(input(prompt))  # aqui ele retorna a mensagem salva no prompt e recebe o input.
        except ValueError:
            pass
# isso é util caso você vá importar a função get_int2 para algum outro arquivo onde a main não irá necessáriamente....
# pedir por um x ou y. Assim o código pode ser mais reaproveitado.


main()
