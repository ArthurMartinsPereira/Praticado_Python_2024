# Pratica sobre listas em python:

alunos = ["Hermione", "Harry", "Ron"]  # Ao usar [] você cria uma lista(array) com todos os valores dentro dela.

for aluno in alunos:    # Esse loop pega os valores da lista individualmente e os salva na variável aluno.
    print(aluno)        # Em seguida eles são printados um de cada vez até a lista acabar.

print("---------------------")
# Outra forma:
for i in range(len(alunos)):
    print(i + 1, alunos[i])

# Esse método utiliza a função 'len', ela puxa o compriemnto da lista, aqui i recebe o valor dela.
# E com esse valor ele printa todos os nomes salvos na lista.
# O i no início está printando a posição na lista, que começaria em 0 então adiciona 1.
