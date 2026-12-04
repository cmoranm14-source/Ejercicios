#====================================================
# EJERCICIO 7: SIMULADOR DE CAFÉ: DOS CAJAS 
#====================================================

# ENTENDER EL PROBLEMA
# ENTRADA:
# 10 clientes que llegan a una fila.
# 2 cajas disponibles para atender.
# Cada cliente tiene un tiempo de atención aleatorio
# entre 30 y 90 segundos.
#
# PROCESO:
# Crear una cola con los 10 clientes.
# Cada caja libre toma al primer cliente de la cola.
# Cada caja ocupada atiende durante 1 segundo.
# Cuando termina de atender, la caja queda libre
# y puede recibir al siguiente cliente.
# El tiempo avanza segundo por segundo hasta
# que todos los clientes hayan sido atendidos.
#
# SALIDA:
# Mostrar cuándo cada caja comienza a atender.
# Mostrar cuándo termina de atender a cada cliente.
# Mostrar el tiempo total de atención.


#====================================================
# 2. BOSQUEJO A MANO
#====================================================
# Clientes iniciales:
# [Cliente-1, Cliente-2, Cliente-3, ..., Cliente-10]
#
# Cajas:
# Caja 1: Libre
# Caja 2: Libre
#
# Segundo 0:
# Caja 1 toma Cliente-1.
# Caja 2 toma Cliente-2.
#
# Mientras trabajan:
# Cada segundo se reduce en 1 el tiempo restante
# de atención de cada cliente.
#
# Cuando una caja termina:
# Queda libre y toma al siguiente cliente de la cola.
#
# El proceso continúa hasta que:
# La cola esté vacía y las dos cajas estén libres.
#
# Resultado:
# Se muestra el tiempo de inicio y finalización
# de cada atención y el tiempo total.


#====================================================
# 3. DESCUBRIR EL PATRÓN
#====================================================
# deque() crea la cola de clientes.
# popleft() entrega el primer cliente a una caja.
# random.randint(30, 90) genera el tiempo de atención.
# cajas = [None, None] representa las dos cajas.
# None significa que la caja está libre.
# any(cajas) comprueba si alguna caja está ocupada.
# El ciclo while continúa mientras haya clientes
# esperando o alguna caja esté atendiendo.
# -= 1 reduce el tiempo restante cada segundo.
#
# PATRÓN:
# Se utiliza una cola FIFO para atender a los clientes
# por orden de llegada y dos cajas que trabajan
# simultáneamente.
# Cuando una caja termina, recibe al siguiente cliente.
# Esto representa un sistema de atención con
# múltiples servidores.


#====================================================
# 4. ESCRIBIR EL CÓDIGO
#====================================================
import random
from collections import deque

random.seed(42)                     # para reproducibilidad
cola = deque([f"Cliente-{i+1}" for i in range(10)])

# Dos cajas: cada una guarda (cliente, tiempo_restante) o None si libre
cajas = [None, None]

segundo = 0

while cola or any(cajas):
    # Cada caja libre agarra al primero
    for i in range(2):
        if cajas[i] is None and cola:
            cliente = cola.popleft()
            tiempo = random.randint(30, 90)
            cajas[i] = [cliente, tiempo]
            print(f"[{segundo}s] Caja {i+1}: atendiendo a {cliente} ({tiempo}s)")

    # Cada caja ocupada trabaja 1 segundo
    for i in range(2):
        if cajas[i]:
            cajas[i][1] -= 1
            if cajas[i][1] == 0:
                print(f"[{segundo+1}s] Caja {i+1}: terminó con {cajas[i][0]}")
                cajas[i] = None

    segundo += 1

print(f"\nTiempo total: {segundo}s")