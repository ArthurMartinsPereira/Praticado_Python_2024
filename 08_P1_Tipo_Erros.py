# Nesta aula eu aprendi sobre exeções:
# O termo exeções se refere aos erros que podem ocorrer durante a execução do código,
# sejam eles por conta do programador ou por causa do usuário fazer algo inesperado.

# Os mais comuns são erros de sintaxe(Escrita), como esquecer uma virgula, ponto ou outra parte relevante do código.

# Durante a execução também podem ocorrer erros quando o código está em funcionamento,
# eles não são sempre aparentes pois geralmente ocorrem por algun valor ou escrita incorreto que tenha sido escritos...
# pelo programador ou com algum erro que tenha sido inputado pelo usuário.

# EX: escrever uma palavra em uma váriavel que armazena apenas números.
# Ou números fracionários numa váriavel de inteiros
# Esses são Erros de Valor.

# Abaixo está um exemplo de como lidar com tais erros:

try:                              # Com o método/statement 'try' pedimos que ele tente executar o código.
    x = int(input("Oque é x? "))
    print(f"X é igual a {x}")
except ValueError:               # O 'except' serve para dizer o que o código deve fazer no caso de uma exceção.
    print("X não é um inteiro")  # Dentro do nosso 'except' foi especificado que em caso de um ValueError ele deve...
                                 # Executar o print "X não é um inteiro".



