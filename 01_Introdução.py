# A função 'print' serve para se escrever oque foi colocado entre os ().
print("Teste Print")

# Já a função 'input' permite que você grave informações escritas pelo usuário.
# Essas informações podem ser salvas em uma variável. Variáveis podem armazernar diversos tipos de dados.
nome = input("Qual é o seu nome?")
print("olá,", nome)
# Ou utilizar uma 'format string (F string)'.
print(f"olá, {nome}")


# Teste 2
# É possivel usar o metodo 'strip' para retirar espaços em branco na resposta do usuário.
# Também pode ser usado o metodo 'capitalize' para tornar a primeira letra maiuscola.
# Nesse caso por ser um nome isso deve ocorrer.
# Exemplos:
# nome2 = nome2.capitalize()
# nome2 = nome2.strip()

# Também pode se usar o metodo 'title', ela torna todas as primeiras letras das palavras em maiuscolas.
# Funções podem ser usadas em sequência.
nome2 = input("Qual é o seu nome?").strip().title()


print("olá,", nome2)


# Teste 3
# Caso você deseje separar o primerio nome do sobrenome é possível utilizar o metodo 'split'.
# Exemplo:
nome3 = input("Qual é o seu nome?").strip().title()

# Teste 'split'.
prim, ulti = nome3.split()

print(f"olá, {prim}")
