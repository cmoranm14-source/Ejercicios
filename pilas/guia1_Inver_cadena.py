# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# una cadena

# Proceso - que hago con eso
# empujar cada letra a la pila, luego desapilar hasta vaciarla

# Salida - que debo mostrar
# la cadena al reves
# Ejemplo de entrada:
# s = "Python"
# Salida esperada:
# nohtyP

# 2) BOSQUEJO A MANO

# s = "Python"

# Push cada letra:
# push('P') -> [P]
# push('y') -> [P, y]
# ...
# push('n') -> [P, y, t, h, o, n]
# (tope = n)

# Pop y concatenar:
# pop() = n -> "n"
# pop() = o -> "no"
# ...
# resultado: "nohtyP"


# 3) DESCUBRIR EL PATRON

# Este es el ejemplo clasico. Muestra el corazon del LIFO:
# lo primero que entro (P) sale al final,
# lo ultimo que entro (n) sale primero.
#
# Nota que Python tiene s[::-1] que hace lo mismo
# en una linea, pero el ejercicio busca entender la pila.


# 4) ESCRIBIR EL CODIGO

def invertir_con_pila(s):
    pila = []
    palabras = s.split()
    for palabra in palabras:
        pila.append(palabra)

    resultado = ""
    while pila:
        if resultado != "":
            resultado += " "
        resultado += pila.pop()
    return resultado


print(invertir_con_pila("Python automatizacion"))    # nohtyP
print(invertir_con_pila("Hola Mundo"))