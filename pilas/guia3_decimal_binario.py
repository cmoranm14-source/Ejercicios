# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# un entero positivo

# Proceso - que hago con eso
# dividir sucesivamente entre 2, apilar residuos, luego desapilar

# Salida - que debo mostrar
# el numero en binario
# Ejemplo de entrada
# n = 13
# Salida esperada
# 1101

# 2) BOSQUEJO A MANO

# 13 / 2 = 6, sobra 1 -> push 1 -> pila: [1]
# 6 / 2 = 3, sobra 0 -> push 0 -> pila: [1, 0]
# 3 / 2 = 1, sobra 1 -> push 1 -> pila: [1, 0, 1]
# 1 / 2 = 0, sobra 1 -> push 1 -> pila: [1, 0, 1, 1]

# Ahora desapilo: 1, 1, 0, 1 -> "1101"


# 3) DESCUBRIR EL PATRON

# Los residuos se generan del bit menos significativo
# al mas significativo, pero el binario se lee al reves.
# Por eso la pila permite obtener el orden correcto.
# Podriamos usar bin(13) -> '0b1101',
# pero el ejercicio es entender el mecanismo.


# 4) ESCRIBIR EL CODIGO
from collections import deque

def binario_a_decimal(s):
    if s == "0":
        return 0

    pila = deque()

    for digito in s:
        pila.append(int(digito))

    decimal = 0
    potencia = 1

    while pila:
        residuo = pila.pop()
        decimal += residuo * potencia
        potencia = potencia * 2  

    return decimal

print(binario_a_decimal('1101'))
