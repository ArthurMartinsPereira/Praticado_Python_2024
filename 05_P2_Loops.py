# Continuação das anotações sobre loops:

# O programa a seguir também escreve "meow". Porém, o usuário escolhe quantas vezes o loop irá repetir.
# Aqui também é mostrado outro uso do 'while', ele pode repetir um loop até que uma condição específica seja atingida.

while True:  # Utilizar o 'while' dessa forma é arriscado, pois, pode gerar um loop infinito se feito incorretamente.
    n = int(input("Esceva um número positivo: "))
    if n > 0:
        break  # O 'break' serve para parar o loop mais recente.

for _ in range(n):
    print("Meow")
