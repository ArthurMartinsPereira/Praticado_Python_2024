# Uma forma de refinar o código que vimos anteriormente e torna-lo mais dinâmico é utilizar um loop toda vez que o
# usuário tentar informar um valor inválido, nesse caso usaremos o 'while'(Ele gera um loop infinito até ser encerrado).

while True:  # Esse código irá continuar a repetir enquanto houver um erro de valor, apenas quando receber um inteiro...
    try:     # ele irá sair do loop e terminar sua execução.
        x = int(input("Oque é x? "))
    except ValueError:
        print("X não é um inteiro")
    else:
        break  # O break deve ser usado dentro de um loop para sair dele, pode ser incluído em: 'if', 'else', 'try', etc
print(f"X é igual a {x}")
