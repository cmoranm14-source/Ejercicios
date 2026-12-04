#====================================================
# EJERCICIO 4: FILA CON TICKETS NUMERADOS 
#====================================================

# ENTENDER EL PROBLEMA
# ENTRADA:
# Nombre del elemento y su nueva prioridad.
#
# PROCESO:
# Buscar el elemento en todas las colas.
# Eliminarlo de su prioridad anterior.
# Agregarlo a la nueva prioridad.
#
# SALIDA:
# Mostrar el resultado del cambio de prioridad.

#====================================================
# 2. BOSQUEJO A MANO
#====================================================
# Colas iniciales:
# Prioridad 3: Luis
# Prioridad 2: Beto
# Prioridad 1: Ana, Diana
#
# Cambiar Ana de prioridad 1 a prioridad 3:
#
# Prioridad 3: Luis, Ana
# Prioridad 2: Beto
# Prioridad 1: Diana

#====================================================
# 3. DESCUBRIR EL PATRÓN
#====================================================
# enumerate() permite recorrer las colas.
# remove() elimina el elemento de su cola anterior.
# append() lo agrega al final de la nueva cola.
# Así mantenemos el orden de llegada entre iguales.

#====================================================
# 4. ESCRIBIR EL CÓDIGO
#====================================================
from collections import deque

cola = deque()
proximo = 1

while True:
    print("\n1.Llega 2.Atender 3.Ver cola 4.Salir")
    op = input("Opción: ")

    if op == "1":
        cola.append(proximo)
        print(f"Ticket {proximo} asignado. {len(cola)} en espera.")
        proximo += 1
    elif op == "2":
        if not cola:
            print("Sin clientes")
        else:
            print(f"Turno {cola.popleft()}")
    elif op == "3":
        print(list(cola))
    elif op == "4":
        break