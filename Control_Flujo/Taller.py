#Ejercicio 1 - Contar de n a 1
#Entender el problema
    #Entrada: Leer el numero N
    #Proceso: Usar un ciclo for para contar desde N hasta 1
    #         El ciclo debe ir disminuyendo de uno en uno   9 8 7 6
    #Salida: Mostrar los números de N hasta 1 
#Bosquejar a mano
    # N = 4
    # 4
    # 3
    # 2
    # 1
    # Salida:
    # 4
    # 3
    # 2
    # 1
# Descubrir el patron
    # Usamos range() para generar los números
    # range(n, 0, -1) empieza en n y termina antes de 0
    # El -1 indica que disminuye de uno en uno
#Escribir el codigo
#n = int(input("N: "))
#for i in range(n, 0, -1):
#    print(i)

#Ejercicio 2 - Sumar pares del 2 al 100
#Entender el problema
    # Entrada: No leemos numero
    # Proceso: Usar un ciclo for para recorrer los números pares del 2 al 100
    #         Inicializar una variable suma en 0
    #         Ir acumulando cada número par
    # Salida: Mostrar la suma de los números pares
# Bosquejar a mano
    # 2 + 4 + 6 + 8 + ... + 100
    # Salida: Suma = 2550

# Descubrir el patron
    # Usamos range(2, 101, 2)   2 es el inicio   
    # 101 es el límite, pero no se incluye
    # 2 indica que avanzamos de dos en dos
    # Usamos suma como acumulador
#Escribir el codigo
#suma = 0
#for i in range(2, 101, 2):
#    suma = suma + i
#print(f"Suma: {suma}")

