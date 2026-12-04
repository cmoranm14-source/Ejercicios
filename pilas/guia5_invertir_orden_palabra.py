# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# una frase con varias palabras

# Proceso - que hago con eso
# separar las palabras, guardarlas en una pila y desapilarlas

# Salida - que debo mostrar
# la frase con las palabras en orden inverso
# Ejemplo de entrada
# s = "Hola Mundo desde Python"
# Salida esperada
# Python desde Mundo Hola

# 2) BOSQUEJO A MANO
# Frase: Hola Mundo desde Python
# Separar las palabras:
# Hola -> push
# Mundo -> push
# desde -> push
# Python -> push
# Pila: [Hola, Mundo, desde, Python]

# Desapilar:
# Python -> pop
# desde -> pop
# Mundo -> pop
# Hola -> pop
# Resultado: Python desde Mundo Hola

# 3) DESCUBRIR EL PATRON
# La pila trabaja con el principio LIFO:
# el ultimo elemento en entrar es el primero en salir.
# split() separa la frase en palabras.
# append() agrega cada palabra a la pila.
# pop() extrae las palabras en orden inverso.
# join() une las palabras para formar la frase final.


# 4) ESCRIBIR EL CODIGO
from collections import deque

def invertir_palabras(frase):
    pila = deque()
    for palabra in frase.split():
        pila.append(palabra)

    resultado = []
    while pila:
        resultado.append(pila.pop())
    return " ".join(resultado)


print(invertir_palabras("Hola Mundo desde Python"))
