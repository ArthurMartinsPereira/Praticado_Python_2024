# Aula sobre Pacotes Python e APIs

# Pacotes são similares as bibliotecas, porém eles são criados terceiros, geralmente outros usuários de python.
# Um dos locais em que podemos encotrar pacotes para download é o site "PyPI" pypi.org
# Gerenciadores de pacotes são utilizados para instalar pacotes através de linhas de comando.
# Eles geralmente já vem com o python, utilizaremos o "pip"

# Também serão utilizados "command line arguments" durante essa aula.
# eles permitem que utilizemos comandos no termianl para executar o código.


# Cowsay:
import cowsay  # Um pacote de exemplo.
import sys  # O sys é a biblioteca em que os "command line arguments estão localizados" eles também serão utilizados.
# Aqui nós utilizamos a função argv da biblioteca sys,
# ela refere-se aos argumentos que podem ser passados durante a execução do código, como um nome por exemplo.
if len(sys.argv) == 2:
    cowsay.cow("Hello, " + sys.argv[1])
#   cowsay.trex("Hello, " + sys.argv[1])


# Aqui nós veremos um exemplo um pouco mais complexo, ele irá buscar informações de um site ou API:


    