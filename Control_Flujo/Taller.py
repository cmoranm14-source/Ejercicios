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
n = int(input("N: "))
for i in range(n, 0, -1):
    print(i)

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
suma = 0
for i in range(2, 101, 2):
    suma = suma + i
print(f"Suma: {suma}")

#Ejercicio 3 - Factorial de N
#Entender el problema 
    #Entrada: Leer el numero 
    #Proceso: Multiplicar los numeros de 1 hasta n
    #Salida: Mostrar el factorial
#Bosquejar a mano
    #numero = 5
    #i = 1   1 * 1 = 1
    #i = 2   1 * 2 = 2
    #i = 3   2 * 3 = 6
    #i = 4   6 * 4 = 24
    #i = 5   24 * 5 = 120
    #Salida: 5! = 120
#Descubrir el patron 
    #El valor lo debemos iniciar en 1 porque sino simpre nos va a dar 0 
    #Usamos un for range(1, numero + 1) para recorrer el valor 
#Escribir el codigo 
numero = int(input("Ingrese un numero: "))
fact = 1
for i in range(1, numero + 1):
    fact = fact * i
print(f"{numero}! = {fact}")

# Ejercicio 4 - Cuántos aprobaron, reprobaron y porcentaje 

# Entender el problema
    # Entrada: Leer n estudiantes y leer sus notas
    # Proceso: Crear un contador para aprobados y otro para reprobados
    #         Si la nota es mayor o igual a 7, sumar un aprobado
    #         Si no, sumar un reprobado
    #         Calcular el porcentaje de aprobación
    # Salida: Mostrar aprobados, reprobados y porcentaje de aprobación

# Bosquejar a mano
    # n = 4
    # aprobados = 0
    # reprobados = 0
    #
    # nota = 8  -> aprobado = 1
    # nota = 6  -> reprobado = 1
    # nota = 10 -> aprobado = 2
    # nota = 9  -> aprobado = 3
    # Porcentaje de aprobación:
    # (3 / 4) * 100 = 75%
    # Salida:
    # Aprobados: 3 de 4
    # Reprobados: 1 de 4
    # Porcentaje de aprobación: 75%
# Descubrir el patron
    # Creamos una condición para comparar la nota
    # Si la nota es mayor o igual a 7, suma uno a aprobados
    # Si no, suma uno a reprobados
    # Para calcular el porcentaje:
    # aprobados / n * 100
# Escribir el codigo
n = int(input("Ingrese la cantidad de estudiantes: "))
aprobados = 0
reprobados = 0
for i in range(n):
    nota = float(input(f"Ingrese la nota del {i + 1} estudiante: "))
    if nota >= 7:
        aprobados += 1
    else:
        reprobados += 1
porcentaje = (aprobados / n) * 100
print(f"Aprobados: {aprobados} de {n}")
print(f"Reprobados: {reprobados} de {n}")
print(f"Porcentaje de aprobación: {porcentaje:.2f}%")

#Ejercicio 5 - Nota mas baja
#Entender el problema
    #Entrada: Leer n estudiantes y las notas 
    #Proceso: Comparar notas y guardar la nota mas baja y actualizar si aparece una menor
    #Salida: Mostrar la nota mas baja
#Bosquejar a mano 
    #n = 4
    #menor = 0
    #nota1 = 7   7 < menor     menor = 7
    #nota2 = 8   8 < menor     menor = 8
    #nota3 = 9   9 < menor     menor = 9
    #nota4 = 6   6 < menor     menor = 9
    #Salida: Nota maxima: 9

#Descubrir el patron
    #Guardar la nota mas baja o actualizar si aparece una menor
    #Para recorrer los n estudiantes usamos for range(n)

#Escribir el codigo 
n = int(input("Ingrese la cantidad de estudiantes: "))
menor = float("inf")
for i in range(n):
    nota = float(input(f"Ingrese nota {i + 1}: "))
    if nota < menor :
        menor = nota
print(f"Nota Menor: {menor}")

# Ejercicio 6 - ¿Es primo?
# Entender el problema
    # Entrada: No necesitamos leer un numero
    # Proceso: Recorrer los numeros desde 2 hasta 100
    #          Comprobar si cada numero es primo
    #          Si es primo, agregarlo a la lista
    # Salida: Mostrar todos los numeros primos
# Bosquejar a mano
    # Numeros primos entre 2 y 100:
    # 2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
    # 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    # 73, 79, 83, 89, 97
# Descubrir el patron
    # Recorremos los numeros desde 2 hasta 100
    # Para cada numero suponemos que es primo
    # Comprobamos si tiene algun divisor
    # Si encontramos un divisor, deja de ser primo
    # Si sigue siendo primo, lo agregamos a la lista
# Escribir el codigo
primos = []
for n in range(2, 101):
    es_primo = True
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            es_primo = False
            break
    if es_primo:
        primos.append(n)
print(f"{primos}")