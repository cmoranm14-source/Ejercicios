# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# acciones que realiza el usuario

# Proceso - que hago con eso
# guardar las acciones en una pila y eliminar la ultima cuando se deshace

# Salida - que debo mostrar
# mostrar las acciones realizadas y el historial actualizado
# Ejemplo de entrada
# hacer A, hacer B, deshacer
# Salida esperada
# Historial: [A]

# 2) BOSQUEJO A MANO
# Hacer accion A -> push A -> Pila: [A]
# Hacer accion B -> push B -> Pila: [A, B]
# Deshacer -> pop B -> Pila: [A]


# 3) DESCUBRIR EL PATRON
# Una pila trabaja con el principio LIFO:
# el ultimo elemento en entrar es el primero en salir.
# append() permite agregar una accion a la pila.
# pop() permite eliminar la ultima accion agregada.
# Por eso, al deshacer, se elimina la accion mas reciente.


# 4) ESCRIBIR EL CODIGO

from collections import deque

historial = deque()

while True:
    print("\n1.Hacer 2.Deshacer 3.Ver historial 4.Salir")
    op = input("Opción: ")

    if op == "1":
        accion = input("Descripción: ")
        historial.append(accion)
        print(f"Hecho: {accion}")

    elif op == "2":
        if not historial:
            print("Nada que deshacer")
        else:
            deshecha = historial.pop()
            print(f"Deshecho: {deshecha}")

    elif op == "3":
        if not historial:
            print("(vacío)")
        else:
            for i, a in enumerate(historial):
                print(f"  {i+1}. {a}")

    elif op == "4":
        break