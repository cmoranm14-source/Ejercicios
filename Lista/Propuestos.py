#Ejercicio 1 - Contar aparicion
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# Una lista de números y un valor a buscar (v)

# Proceso — qué hago con eso
# Recorrer la lista elemento por elemento comparando si cada número es igual a v, 
# o usar el método nativo de Python para contar ocurrencias.

# Salida — qué debo mostrar
# El número total de veces que aparece el valor en la lista.


#2 "BOSQUEJO A MANO:"
# lista = [1, 3, 2, 3, 4, 3, 5], v = 3
# count = 0

# x = 1 → 1 == 3 (Falso)  → count = 0
# x = 3 → 3 == 3 (Verdadero) → count = 1
# x = 2 → 2 == 3 (Falso)  → count = 1
# x = 3 → 3 == 3 (Verdadero) → count = 2
# x = 4 → 4 == 3 (Falso)  → count = 2
# x = 3 → 3 == 3 (Verdadero) → count = 3
# x = 5 → 5 == 3 (Falso)  → count = 3

# Resultado final: 3 aparece 3 veces.


#3 "DESCUBRIR EL PATRON:"
# El conteo manual recorre linealmente la estructura acumulando coincidencias en una variable de control.
# Python encapsula esta lógica repetitiva de manera ultra eficiente en el método incorporado `lista.count(v)`, 
# el cual está escrito y optimizado en C por debajo.


#4 "ESCRIBIR EL CODIGO:"
lista = [1, 3, 2, 3, 4, 3, 5]
v = 3

count = 0
for x in lista:
    if x == v:
        count += 1
print(f"{v} aparece {count} veces")

print(f"{v} aparece {lista.count(v)} veces")

#Ejercicio 2 - Invertir lista
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# Una lista de elementos.

# Proceso — qué hago con eso
# Invertir el orden de sus elementos recorriendo índices hacia atrás o usando funciones nativas.

# Salida — qué debo mostrar
# Una nueva lista con los elementos en orden inverso.


#2 "BOSQUEJO A MANO:"
# lista = [1, 2, 3, 4, 5]
# Bucle con range(4, -1, -1) (índices: 4, 3, 2, 1, 0)
# i = 4 → 5
# i = 3 → 4
# i = 2 → 3
# i = 1 → 2
# i = 0 → 1
# Resultado: [5, 4, 3, 2, 1]


#3 "DESCUBRIR EL PATRON:"
# Recorrer la lista de atrás hacia adelante muestra cómo funcionan los índices inversos,
# pero Python lo resuelve de forma directa con slicing ([::-1]) o con la función `reversed()`.


#4 "ESCRIBIR EL CODIGO:""
def InvertirLista():
    lista = [1, 2, 3, 4, 5]

    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    print(invertida)

    print(lista[::-1])

    print(list(reversed(lista)))

#Ejercicio 3 - Numeros unicos 
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# Una lista de números con elementos duplicados.

# Proceso — qué hago con eso
# Filtrar los duplicados ya sea de forma manual comprobando existencia, 
# convirtiendo a un conjunto (set) o usando un diccionario (dict.fromkeys).

# Salida — qué debo mostrar
# Una lista limpia únicamente con los elementos únicos.


#2 "BOSQUEJO A MANO:"
# nums = [1, 3, 2, 3, 4, 1, 5, 2]
# unicos = []

# x = 1 → no está → unicos = [1]
# x = 3 → no está → unicos = [1, 3]
# x = 2 → no está → unicos = [1, 3, 2]
# x = 3 → ya está → se omite
# x = 4 → no está → unicos = [1, 3, 2, 4]
# x = 1 → ya está → se omite
# x = 5 → no está → unicos = [1, 3, 2, 4, 5]
# x = 2 → ya está → se omite

# Resultado final: [1, 3, 2, 4, 5]


#3 "DESCUBRIR EL PATRON:"
# Filtrar manualmente preserva el orden iterando y validando duplicados. 
# Usar `set()` es muy rápido pero desordena los elementos. 
# `dict.fromkeys()` es la solución ideal en Python para eliminar duplicados de forma rápida y manteniendo el orden original.


#4 "ESCRIBIR EL CODIGO:"
def NumerosUnicos():
    nums = [1, 3, 2, 3, 4, 1, 5, 2]

    # Manual (mantiene orden)
    unicos = []
    for x in nums:
        if x not in unicos:
            unicos.append(x)
    print(unicos)                       # [1, 3, 2, 4, 5]

    # Rápido (NO mantiene orden)
    print(list(set(nums)))

    # Rápido MANTENIENDO orden (Python 3.7+)
    print(list(dict.fromkeys(nums)))    # [1, 3, 2, 4, 5]   

#Ejercicio 4 - Segundo Mayor 
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# Una lista de números desordenada.

# Proceso — qué hago con eso
# Recorrer la lista una sola vez manteniendo dos variables de control (el mayor y el segundo mayor), 
# actualizándolas conforme encontramos números más grandes.

# Salida — qué debo mostrar
# El número mayor y el segundo mayor valor de la lista.


#2 "BOSQUEJO A MANO:"
# nums = [5, 2, 9, 7, 9, 3, 8]
# Inicial: mayor = -inf, segundo = -inf

# n = 5 → 5 > mayor (-inf) → segundo = -inf, mayor = 5
# n = 2 → 2 > 5 (no), 2 > -inf y 2 < 5 → segundo = 2 (mayor = 5)
# n = 9 → 9 > 5 (sí) → segundo = 5, mayor = 9
# n = 7 → 7 > 9 (no), 7 > 5 y 7 < 9 → segundo = 7 (mayor = 9)
# n = 9 → 9 > 9 (no), 9 > 7 y 9 < 9 (falso) → sin cambios
# n = 3 → 3 > 9 (no), 3 > 7 (falso) → sin cambios
# n = 8 → 8 > 9 (no), 8 > 7 y 8 < 9 → segundo = 8 (mayor = 9)

# Resultado final: Mayor: 9, Segundo: 8.


#3 "DESCUBRIR EL PATRON:"
# Rastrear los dos valores más altos en una sola pasada ($O(n)$) evita ordenar la lista completa, 
# actualizando de forma inteligente al campeón actual y desplazando al anterior al puesto de segundo.


#4 "ESCRIBIR EL CODIGO:"
def SegundoMayor():
    nums = [5, 2, 9, 7, 9, 3, 8]

    mayor = float("-inf")
    segundo = float("-inf")

    for n in nums:
        if n > mayor:
            segundo = mayor     
            mayor = n
        elif n > segundo and n < mayor:
            segundo = n

    print(f"Mayor: {mayor}")
    print(f"Segundo: {segundo}")

#Ejercicio 5 - Fusionar dos listas 
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# Dos listas ordenadas de números (a y b).

# Proceso — qué hago con eso
# Recorrer ambas listas simultáneamente usando dos punteros (i, j), 
# comparando los elementos actuales y añadiendo el menor a una lista de resultados, 
# para finalmente anexar los elementos restantes de la lista que no haya terminado.

# Salida — qué debo mostrar
# Una única lista fusionada que mantiene el orden ascendente.


#2 "BOSQUEJO A MANO:"
# a = [1, 3, 5, 7], b = [2, 4, 6, 8, 10]
# i = 0 (1), j = 0 (2), resultado = []

# i=0, j=0: 1 <= 2 → resultado = [1], i = 1
# i=1, j=0: 3 <= 2 (Falso) → resultado = [1, 2], j = 1
# i=1, j=1: 3 <= 4 → resultado = [1, 2, 3], i = 2
# i=2, j=1: 5 <= 4 (Falso) → resultado = [1, 2, 3, 4], j = 2
# i=2, j=2: 5 <= 6 → resultado = [1, 2, 3, 4, 5], i = 3
# i=3, j=2: 7 <= 6 (Falso) → resultado = [1, 2, 3, 4, 5, 6], j = 3
# i=3, j=3: 7 <= 8 → resultado = [1, 2, 3, 4, 5, 6, 7], i = 4 (Fin de 'a')
# Fin del while. Añadimos restos: resultado.extend(b[3:]) → añade [8, 10]

# Resultado final: [1, 2, 3, 4, 5, 6, 7, 8, 10]


#3 "DESCUBRIR EL PATRON:"
# Fusionar listas con dos punteros permite combinar secuencias ordenadas de forma muy eficiente ($O(n + m)$), 
# seleccionando siempre el valor menor y vaciando los elementos sobrantes al final.


#4 "ESCRIBIR EL CODIGO:"
def ListasOrdenadas():
    a = [1, 3, 5, 7]
    b = [2, 4, 6, 8, 10]

    resultado = []
    i = j = 0

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1

    resultado.extend(a[i:])
    resultado.extend(b[j:])

    print(resultado) 