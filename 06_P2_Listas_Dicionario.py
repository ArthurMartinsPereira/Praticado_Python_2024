# Estudando a função 'dict', em pythonele seria algo como um dicionario, onde você associa valores a certos "objetos".
# Ao contrário das listas o dict é como um dicionário. Em outras palavras, você pode assiciar valores uns com os outros.
# Eles armazenam dados em um formato de 'chave:valor'.

# Um exemplo abaixo:
alunos = {"Hermione": "Grifinória",
          "Harry": "Grifinória",
          "Ron": "Grifinória",
          "Draco": "Soncerina"
          }

# Dicionários te permitem utilizar palavras como indices, o código abaixo irá printar a casa que foi dada aos alunos:
print(alunos["Hermione"])
print(alunos["Harry"])

print("---------------------")

# Agora um exemplo do uso de um 'dict' através de um loop:
for aluno in alunos:   # por padrão o 'for' em um 'dict' vai iterar todas as 'chaves', nesse caso, os nomes.
    print(aluno, alunos[aluno], sep=", ")

# A primeira parte desse 'print' printa os alunos,
# a segunda as busca as casas(valor) através dos nomes(chaves).
# a terceira serve para mudar o valor do prarâmetro 'sep' da função 'print', adicionando uma virgula.
