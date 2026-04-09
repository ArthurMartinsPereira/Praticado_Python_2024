# Dentro do python é possivel criar suas próprias funções através do 'def', ela é uma forma de definir novas funções.
# Funções devem ser declaradas antes de serem usadas, caso o contrário haverá um erro.

# Exemplo:
# Ao criar a função 'main' é possivel chamar outras funções independentemente da ordem que foram criadas.
# Seja em cima dela ou embaixo, antes dela ou depois. Aqui a 'main' servirá como a função principal do nosso código.
def main():
    nome = input("Escreva seu nome: ")
    ola(nome)  # o valor da variável 'nome' será transferido para a o 'pr', substituindo seu valor original (Mundo).


def ola(pr="Mundo"):  # O 'pr' vai servir como o prâmetro dessa função. O valor padrão dado ao parâmetro 'pr' foi Mundo.
    print("Olá,", pr)  # Printa o Olá e o valor do 'pr'. Parâmetros podem ser nomeados como você desejar.


main()
# Ao chamar a função 'main' no fim do código você a executa, e como o a 'ola' também já foi lida não havera erro.
