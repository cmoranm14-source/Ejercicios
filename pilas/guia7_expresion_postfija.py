# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# una expresion matematica en notacion postfija

# Proceso - que hago con eso
# guardar los numeros en una pila y realizar las operaciones
# cuando aparece un operador

# Salida - que debo mostrar
# el resultado de la expresion
# Ejemplo de entrada
# "3 4 + 5 *"
# Salida esperada
# 35

# 2) BOSQUEJO A MANO
# Expresion: 3 4 + 5 *
# 3 -> push = Pila: [3]
# 4 -> push =  Pila: [3, 4]

# + -> pop 4 y pop 3
# 3 + 4 = 7 -> push
# Pila: [7]

# 5 -> push
# Pila: [7, 5]

# * -> pop 5 y pop 7
# 7 * 5 = 35 -> push
# Resultado: 35

# 3) DESCUBRIR EL PATRON
# Los numeros se guardan en la pila.
# Cuando aparece un operador, se extraen dos numeros,
# se realiza la operacion y se guarda el resultado.
# Al final, queda el resultado de la expresion.


# 4) ESCRIBIR EL CODIGO
from collections import deque

def evaluar_postfija(expr):
    pila = deque()
    for token in expr.split():
        if token in "+-*/":
            b = pila.pop()      # OJO al orden: b sale primero
            a = pila.pop()
            if token == "+": pila.append(a + b)
            elif token == "-": pila.append(a - b)
            elif token == "*": pila.append(a * b)
            elif token == "/": pila.append(a / b)
        else:
            pila.append(int(token))
    return pila.pop()


print(evaluar_postfija("3 4 +"))         # 7
print(evaluar_postfija("3 4 + 5 *"))     # 35
print(evaluar_postfija("5 1 2 + 4 * + 3 -"))  # 14