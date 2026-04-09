# Outro tipo de erro que pode aparecer está relacionado a forma que o código foi escrito.
# As vezes a pricipio pode até não parecer que está errado, mas ao rodar o código um erro será gerado.

# Exemplo com erro:
# Se escrevermos um código assim um erro diferente do anterior vai aparecer se nós inserirmos um valor que não é int.

# try:
#     x = int(input("Oque é x? "))
# except ValueError:
#     print("X não é um inteiro")
# print(f"X é igual a {x}")

# Ao tentarmos escrever cat por exemplo, um erro aparecerá dizendo que x não foi definido.
# Mesmo que tenhamos definido ele na linha 2. Isso ocorre pois o erro de escrita foi detectado antes do valor ser...
# gravado na variável, então ao chamarmos ela no final através do print ela vem como não definida.
# E por conta do print não estar indentado nem no 'try' ou no 'except', ele sempre será executado no final.

# Exemplo correto:
try:
    x = int(input("Oque é x? "))
except ValueError:
    print("X não é um inteiro")
else:                          # o 'else' faz com que apenas se um erro não for gerado o print seja executado.
    print(f"X é igual a {x}")  # Assim previnindo o erro pois o print será apenas do 'else' ou o do 'except'.
