#====================================================
# EJERCICIO 2: SIMULADOR DE IMPRESORA 
#====================================================

# ENTENDER EL PROBLEMA
# ENTRADA:
# Documentos con nombre y cantidad de páginas.
#
# PROCESO:
# Crear una cola y procesar los documentos
# en el mismo orden en que llegaron.
#
# SALIDA:
# Mostrar el documento, su tiempo de impresión
# y el tiempo total acumulado.

#====================================================
# 2. BOSQUEJO A MANO
#====================================================
# Cola:
# A(5 páginas), B(2 páginas), C(10 páginas)
#
# A -> 5 * 2 = 10 segundos
# B -> 2 * 2 = 4 segundos
# C -> 10 * 2 = 20 segundos
#
# Total = 10 + 4 + 20 = 34 segundos

#====================================================
# 3. DESCUBRIR EL PATRÓN
#====================================================
# Utilizamos una cola FIFO:
# El primero en entrar es el primero en salir.
#
# append() agrega un documento.
# popleft() procesa el primer documento.
# tiempo_total acumula los segundos.

#====================================================
# 4. ESCRIBIR EL CÓDIGO
#====================================================
from collections import deque

def procesar_impresora(trabajos):
    cola = deque(trabajos)
    tiempo_total = 0
    cancelar = input("Nombre del archivo a cancelar (Enter para ninguno): ")
    if cancelar:
        for nombre, paginas in cola:
            if nombre == cancelar:
                cola.remove((nombre, paginas))
                print(f"Cancelado {cancelar}")
    while cola:
        nombre, paginas = cola.popleft()      # FIFO: el primero en llegar
        tiempo = paginas * 2
        tiempo_total += tiempo
        print(f"Imprimiendo {nombre}: {paginas} páginas → {tiempo}s "
              f"(acumulado {tiempo_total}s)")

    return tiempo_total

# --- Uso ---
trabajos = [
    ("Contrato.pdf", 5),
    ("Recibo.pdf", 2),
    ("Manual.pdf", 10),
]

total = procesar_impresora(trabajos)
print(f"\nTiempo total: {total}s")