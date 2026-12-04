# 1) ENTENDER EL PROBLEMA

# Entrada - que me dan
# una cadena con simbolos

# Proceso - que hago con eso
# usar una pila: apilar aperturas, al cerrar comprobar match

# Salida - que debo mostrar
# True si esta balanceado, False si no

# Ejemplo de entrada
# s = "({[]})"

# Salida esperada
# True


# 2) BOSQUEJO A MANO

# "({[]})"

# ( -> push  -> pila: [(]
# { -> push  -> pila: [(, {]
# [ -> push  -> pila: [(, {, []
# ] -> pop [ -> match -> pila: [(, {]
# } -> pop { -> match -> pila: [(]
# ) -> pop ( -> match -> pila: []

# Pila vacia al final -> balanceado

# Ejemplo malo:
# "({[)]}"
# [ -> push
# ) -> pop [ -> NO match
# Resultado: False


# 3) DESCUBRIR EL PATRON

# Este es el uso clasico de la pila.
# Cada vez que veo una apertura, la apilo.
# Cada vez que veo un cierre, el tope de la pila
# debe ser su pareja.
#
# Al final la pila debe quedar vacia.
# Si sobra algo, hay una apertura sin cerrar.


# 4) ESCRIBIR EL CODIGO
from collections import deque

def paren_balanceado(s):
    pila = deque()
    nueva_pila = deque()
    parejas = {")": "(", "]": "[", "}": "{"}   # cierre → apertura

    for i, ch in enumerate(s):
        if ch in "([{":
            # Es apertura, la apilo
            pila.append(ch)
            nueva_pila.append(i)
        elif ch in ")]}":
            # Es cierre, tope debe ser su pareja
            if not pila or pila.pop() != parejas[ch]:
                pos_error = nueva_pila.pop() if nueva_pila else i
                return f"Error en pos {i}: no combina con lo abierto en pos {pos_error}"

    # Al final: si sobra algo en la pila, hay aperturas sin cerrar
    if len(pila) == 0 :
        return True 
    else:
        return f"Error en: {nueva_pila.pop()} nunca se cerro"


# Pruebas
tests = ["()", "({[]})", "()[]{}", "(]", "({[)]}", "((("]
for t in tests:
    print(f"{t!r:15} → {paren_balanceado(t)}")


from collections import deque


def paren_balanceado(s):
    pila = deque()
    parejas = {")": "(", "]": "[", "}": "{"}  # cierre -> apertura

    for i, ch in enumerate(s):
        if ch in "([{":
            # Es apertura, la apilo
            pila.append((ch, i))

        elif ch in ")]}":
            # Es cierre, tope debe ser su pareja
            if not pila:
                return f"Error en posicion {i}: cierre sin apertura"

            apertura, posicion = pila.pop()

            if apertura != parejas[ch]:
                return f"Error en posicion {i}: se esperaba cerrar {apertura}"

    # Comprobar si quedaron aperturas sin cerrar
    if pila:
        apertura, posicion = pila[-1]
        return f"Error en posicion {posicion}: apertura sin cerrar"

    return "Balanceado"


# Pruebas

tests = ["()", "({[]})", "()[]{}", "(]", "({[)]}", "((("]

for t in tests:
    print(f"{t!r:15} -> {paren_balanceado(t)}")