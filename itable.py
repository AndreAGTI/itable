# -- Programa que exibe a tabuada de um número digitado pelo usuário -- #

n = int(input("Tabuada do: "))

contador = 1

while contador <= 10:
    print(f" {n} X {contador} = {n * contador}")
    contador = contador + 1
