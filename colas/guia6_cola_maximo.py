#====================================================
# EJERCICIO 6: COLA CON MÁXIMO (HISTORICO)
#====================================================

# ENTENDER EL PROBLEMA
# ENTRADA:
# Una serie de números: 5, 3, 8, 2.
#
# PROCESO:
# Crear una cola para almacenar los números.
# Agregar cada número al final de la cola.
# Comparar cada número para identificar el máximo.
# Extraer los números en orden de llegada.
#
# SALIDA:
# Mostrar los números que salen de la cola.
# Mostrar el número máximo que se ha ingresado.


#====================================================
# 2. BOSQUEJO A MANO
#====================================================
# Números de entrada:
# [5, 3, 8, 2]
#
# Cola después de ingresar los números:
# [5, 3, 8, 2]
#
# Comparación del máximo:
# 5 > -infinito -> máximo = 5
# 3 < 5         -> máximo = 5
# 8 > 5         -> máximo = 8
# 2 < 8         -> máximo = 8
#
# Extracción de la cola:
# Sale 5 -> [3, 8, 2]
# Sale 3 -> [8, 2]
# Sale 8 -> [2]
# Sale 2 -> []
#
# Resultado:
# Números: 5, 3, 8, 2
# Máximo visto: 8


#====================================================
# 3. DESCUBRIR EL PATRÓN
#====================================================
# deque() crea una cola.
# append() agrega un número al final.
# popleft() extrae el primer número ingresado.
# float("-inf") representa un valor menor que
# cualquier número real.
# if permite comparar cada número con el máximo.
#
# PATRÓN:
# Cada vez que ingresa un número, se compara
# con el máximo registrado.
# Si es mayor, se actualiza el máximo.
# La cola conserva el orden de llegada (FIFO).
# Así podemos conocer el máximo visto mientras
# los números se procesan.

#====================================================
# 4. ESCRIBIR EL CÓDIGO
#====================================================
from collections import deque

class ColaConMax:
    def __init__(self):
        self._datos = deque()
        self._max_visto = float("-inf")

    def encolar(self, v):
        self._datos.append(v)
        if v > self._max_visto:
            self._max_visto = v

    def desencolar(self):
        if not self._datos:
            raise IndexError("vacía")
        return self._datos.popleft()

    def maximo_visto(self):
        return self._max_visto


c = ColaConMax()
for x in [5, 3, 8, 2]:
    c.encolar(x)
while c._datos:
    print(c.desencolar())
print("Máximo visto:", c.maximo_visto())