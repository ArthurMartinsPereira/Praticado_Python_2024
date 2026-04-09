# Sobre o método match:
# Caso os valores se encaixem nos que foram declarados uma das respostas especificadas será retornada.

# Exemplo:
nome = input("Qual seu nome? ")

match nome:
    case "Harry" | "Hermione" | "Ron":
        print("Grifinória")
    case "Draco" | "Snape":
        print("Sonserina")
    case _:   # Caso o nome não se encaixe em nenhuma opção essa menssagem padrão é printada.
        print("Quem?")
