#Ejercicio 1 - Pasajeros 
#1 "ENTENDER EL PROBLEMA:"
#--Entrada — qué me dan
# opción del menú y datos

#Proceso — qué hago con eso
#operaciones sobre la lista con validaciones

#Salida — qué debo mostrar
#resultado de cada acción

#2 "BOSQUEJO A MANO:"
#class Pasajero(nombre, cedula)

# lista = []
# menú:
#   1. Agregar    → lista.append(Pasajero(...))
#   2. Listar     → for p in lista: print(p)
#   3. Buscar     → next((p for p in lista if p.cedula==ced), None)
#   4. Modificar  → buscar + p.nombre = nuevo
#   5. Eliminar   → lista[:] = [p for p in lista if p.cedula != ced]
#   6. Salir      → break

#3 "DESCUBRIR EL PATRÓN:"
#El truco elegante para buscar es next((p for p in lista if p.cedula == ced), None):
# recorre la lista hasta encontrar el primero que cumple, o retorna None si no existe.

#Para eliminar hay dos formas: (a) lista.remove(p) con el objeto encontrado, o (b) reconstruir la lista sin él con list comprehension.
#  La segunda es más «pythonica».

#4 "ESCRIBIR EL CÓDIGO:"
class Pasajero:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


def buscar_por_cedula(lista, ced):
    """Retorna el objeto o None."""
    return next((p for p in lista if p.cedula == ced), None)


# --- Programa principal ---
lista = []

while True:
    print("\n--- MENÚ ---")
    print("1.Agregar 2.Listar 3.Buscar 4.Modificar 5.Eliminar 6.Salir")
    op = input("Opción: ")

    if op == "1":
        nom = input("Nombre: ")
        ced = input("Cédula: ")
        if buscar_por_cedula(lista, ced):
            print("Ya existe un pasajero con esa cédula")
        else:
            lista.append(Pasajero(nom, ced))
            print("Agregado ✓")

    elif op == "2":
        if not lista:
            print("No hay pasajeros")
        for i, p in enumerate(lista):
            print(f"[{i}] {p}")

    elif op == "3":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        print(p if p else "No existe")

    elif op == "4":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        if p:
            p.nombre = input("Nuevo nombre: ")
            print("Modificado ✓")
        else:
            print("No existe")

    elif op == "5":
        ced = input("Cédula: ")
        p = buscar_por_cedula(lista, ced)
        if p:
            lista.remove(p)
            print("Eliminado ✓")
        else:
            print("No existe")

    elif op == "6":
        break

#Ejercicio 2 - Notas
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# N, lista de nombres y lista de notas

# Proceso — qué hago con eso
# recorridos en paralelo para calcular estadísticas

# Salida — qué debo mostrar
# todas las métricas

#2 "BSOQUEJO A MANO:"
# nombres = ["Ana", "Luis", "Diana"]
# notas   = [ 8,     6,      10 ]

# promedio = (8+6+10) / 3 = 8.0
# máxima   = 10 (índice 2 → Diana)
# aprobados = 2 (8>=7, 10>=7)

#3 "DESCUBRIR EL PATRON:"
# Este ejercicio junta 4 patrones en uno: acumulador (suma), campeón (máximo), contador (aprobados) y búsqueda (nombre del máximo).

# Fíjate en el uso de listas paralelas: nombres[i] y notas[i] se refieren a la misma persona. 
# En el módulo siguiente verás cómo un dict o una clase mejora esto.

#4 "ESCRIBIR EL CODIGO:"
nombres = ["Ana", "Luis", "Diana", "Beto", "Elena"]
notas   = [ 8,     6,      10,      7,      5]

# Python trae todo esto:
print(f"Promedio: {sum(notas) / len(notas):.2f}")
print(f"Máxima: {max(notas)}")
print(f"Mínima: {min(notas)}")

# Aprobados: filtro + len
aprobados = [n for n in notas if n >= 7]
print(f"Aprobados: {len(aprobados)} de {len(notas)}")

# Mejor estudiante: índice del máximo
idx_max = notas.index(max(notas))
print(f"Mejor: {nombres[idx_max]} con {notas[idx_max]}")

# --- Versión manual (para entender qué hace por dentro) ---
suma = 0
maxima = notas[0]
minima = notas[0]
idx_max_manual = 0
aprob_manual = 0

for i in range(len(notas)):
    suma += notas[i]
    if notas[i] > maxima:
        maxima = notas[i]
        idx_max_manual = i
    if notas[i] < minima:
        minima = notas[i]
    if notas[i] >= 7:
        aprob_manual += 1

print(f"\nManual → prom: {suma/len(notas):.2f}, máx: {maxima}, aprob: {aprob_manual}")

#Ejercicio 3 - Ordenar Lista
#1 "ENTENDER EL PROBLEMA:"
# Entrada — qué me dan
# una lista de números desordenada

# Proceso — qué hago con eso
# recorrer varias veces intercambiando pares consecutivos

# Salida — qué debo mostrar
# la lista ordenada

#2 "BSOQUEJO A MANO:"
#[5, 2, 8, 1, 9]

# Vuelta 1:
#   5>2 → swap → [2, 5, 8, 1, 9]
#   5<8 → nada
#   8>1 → swap → [2, 5, 1, 8, 9]
#   8<9 → nada
# Vuelta 2:
#   2<5 → nada
#   5>1 → swap → [2, 1, 5, 8, 9]
#   5<8, 8<9 → nada
# Vuelta 3:
#   2>1 → swap → [1, 2, 5, 8, 9]


#3 "DESCUBRIR EL PATRON:"
#El bubble sort funciona comparando parejas consecutivas y las intercambia si están 
# desordenadas. Después de cada vuelta, el más grande queda al final (por eso «burbuja»).

#Es lento (O(n²)) — solo se enseña por su claridad conceptual.
#  En la vida real siempre usa lista.sort().


#4 "ESCRIBIR EL CODIGO:"
def bubble_sort(lista):
    n = len(lista)
    # Copia para no modificar el original
    arr = lista[:]
    for vuelta in range(n - 1):
        # Bandera para optimizar: si en una vuelta no hubo swaps, ya está ordenado
        hubo_swap = False
        for i in range(n - 1 - vuelta):
            if arr[i] > arr[i + 1]:
                # Intercambio en una línea
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                hubo_swap = True
        if not hubo_swap:
            break
    return arr


# --- Uso ---
notas = [5, 2, 8, 1, 9, 3, 7]

# Nuestra versión
ordenada = bubble_sort(notas)
print(ordenada)                            # [1, 2, 3, 5, 7, 8, 9]

# La versión de Python (usa Timsort, mucho más rápido)
copia = notas[:]                           # copia para no romper el original
copia.sort()
print(copia)                               # [1, 2, 3, 5, 7, 8, 9]

# Descendente
copia.sort(reverse=True)
print(copia)                               # [9, 8, 7, 5, 3, 2, 1]

# Ordenar por criterio (ej. por longitud del string)
palabras = ["python", "a", "código", "el"]
palabras.sort(key=len)
print(palabras)                            # ['a', 'el', 'python', 'código']

#Ahora tú
#Implementa selection sort: en cada vuelta busca el mínimo del resto y lo coloca al inicio.
def selection_sort(lista):
    n = len(lista)
    # Copia para no modificar el original
    arr = lista[:]
    for i in range(n - 1):
        # Suponemos que el mínimo está en la posición actual
        min_idx = i
        # Buscamos el mínimo en el resto de la lista (desde i + 1 hasta el final)
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # Intercambiamos el mínimo encontrado con el elemento de la posición actual
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


# --- Uso ---
notas = [5, 2, 8, 1, 9, 3, 7]

# Nuestra versión con Selection Sort
ordenada = selection_sort(notas)
print(ordenada)  # [1, 2, 3, 5, 7, 8, 9]

# La versión de Python (usa Timsort, mucho más rápido)
copia = notas[:]  # copia para no romper el original
copia.sort()
print(copia)  # [1, 2, 3, 5, 7, 8, 9]

# Descendente
copia.sort(reverse=True)
print(copia)  # [9, 8, 7, 5, 3, 2, 1]

# Ordenar por criterio (ej. por longitud del string)
palabras = ["python", "a", "código", "el"]
palabras.sort(key=len)
print(palabras)  # ['a', 'el', 'python', 'código']