#====================================================
# EJERCICIO 5: ROUND-ROBIN (TURNO ROTATIVO)
#====================================================

#ENTENDER EL PROBLEMA
# ENTRADA:
# Tres jugadores: Ana, Beto y Carlos.
# Cantidad de turnos: 10.
#
# PROCESO:
# Crear una cola con los jugadores.
# Sacar al primer jugador para realizar su turno.
# Colocarlo nuevamente al final de la cola.
# Repetir el proceso 10 veces.
#
# SALIDA:
# Mostrar el número de turno y el jugador
# que participa en cada turno.


#====================================================
# 2. BOSQUEJO A MANO
#====================================================
# Cola inicial:
# [Ana, Beto, Carlos]
#
# Turno 1: Ana    -> [Beto, Carlos, Ana]
# Turno 2: Beto   -> [Carlos, Ana, Beto]
# Turno 3: Carlos -> [Ana, Beto, Carlos]
# Turno 4: Ana    -> [Beto, Carlos, Ana]
# Turno 5: Beto   -> [Carlos, Ana, Beto]
# Turno 6: Carlos -> [Ana, Beto, Carlos]
# Turno 7: Ana    -> [Beto, Carlos, Ana]
# Turno 8: Beto   -> [Carlos, Ana, Beto]
# Turno 9: Carlos -> [Ana, Beto, Carlos]
# Turno 10: Ana   -> [Beto, Carlos, Ana]
#
# Resultado:
# Ana, Beto, Carlos, Ana, Beto,
# Carlos, Ana, Beto, Carlos, Ana


#====================================================
# 3. DESCUBRIR EL PATRÓN
#====================================================
# deque() crea la cola de jugadores.
# popleft() saca al primer jugador.
# append() coloca al jugador al final.
# for repite el proceso 10 veces.
#
# PATRÓN:
# El primer jugador sale, realiza su turno
# y regresa al final de la cola.
# Así todos participan de manera rotativa.
# Este método se conoce como ROUND-ROBIN.

#====================================================
# 4. ESCRIBIR EL CÓDIGO
#====================================================
from collections import deque

jugadores = deque(["Ana", "Beto", "Carlos"])

for turno in range(10):
    actual = jugadores.popleft()      # sale del frente
    print(f"Turno {turno+1}: {actual}")
    jugadores.append(actual)          # vuelve al final