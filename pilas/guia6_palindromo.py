# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# una palabra o frase

# Proceso - que hago con eso
# convertir a minusculas, eliminar espacios,
# apilar la mitad izquierda y comparar con la mitad derecha

# Salida - que debo mostrar
# indicar si es palindromo o no
# Ejemplo de entrada:
# s = "reconocer"
# Salida esperada:
# Si, es palindromo


# 2) BOSQUEJO A MANO
# Palabra: reconocer
# Mitad izquierda:
# r -> push
# e -> push
# c -> push
# o -> push
# Pila: [r, e, c, o]

# Saltar la letra central: n
# Comparar la mitad derecha:
# o -> pop y comparar
# c -> pop y comparar
# e -> pop y comparar
# r -> pop y comparar
# Todas las letras coinciden.
# Resultado: Si, es palindromo

# 3) DESCUBRIR EL PATRON
# Una pila trabaja con el principio LIFO:
# el ultimo elemento en entrar es el primero en salir.
# Se guarda la mitad izquierda de la palabra.
# Luego se compara con la mitad derecha.
# Si todas las letras coinciden, es un palindromo.
# Si la palabra tiene una cantidad impar de letras,
# se ignora la letra central.


# 4) ESCRIBIR EL CODIGO
from collections import deque

def es_palindromo(s):
    s = s.lower().replace(" ", "")     # normaliza
    pila = deque()

    # Apila la mitad izquierda
    mitad = len(s) // 2
    for i in range(mitad):
        pila.append(s[i])

    # Compara con la mitad derecha (saltando el central si len es impar)
    inicio_der = mitad + (1 if len(s) % 2 == 1 else 0)
    for i in range(inicio_der, len(s)):
        if pila.pop() != s[i]:
            return False
    return True


for p in ["ana", "reconocer", "python", "anita lava la tina"]:
    print(f"{p!r}: {es_palindromo(p)}")