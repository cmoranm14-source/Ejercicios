#Ejercicio 1 - Funcion area de rectangulo
#Entender el problema
    #Entrada: Leer base y altura
    #Proceso: multiplicar la base por la altura dentro de una funcion
    #Salida:Mostrar el area
#Bosquejar a mano 
    #base = 5
    #altura = 3
    #area = 5 * 3 = 15
    #Salida: area: 15
#Descrubrir el patron 
    #Multiplicar base con el altura para sacar el area
#Escribir el patron
def area_rectangulo(base, altura):
    return base * altura
base = int(input("Ingrese la base: "))
altura = int(input("Ingrese la altura: "))
area = area_rectangulo(base, altura)
print(f"El area es: {area}")

#Ejercicio 2 - Funcion maximo de tres 
#Entender el problema 
    #Entrada: Leer los tres valores a, b, c 
    #Proceso: Compara los valores y cual de ellos es mayor 
    #Salida: Mostrar el numero mayor
#Bosquejar a mano
    #Def maximo(10, 8, 9)
    #10 > 8 y 10 > 9    si guardamos 10 como mayor
    #8 > 10 y 8 > 9     no es mayor que de los tres 
    #9 > 10 y 9 > 8     es mayor que 8 pero no de los dos 
    #Salida: El mayor es 10

#Descubrir el patron
    #Usamos una funcion para reutilizar el codigo cuando sea necesario
    #Comparamos con condicionales para ver que numero es el mayor
#Escribir el codigo
def maximo(a, b, c):
    mayor = a
    if b > mayor: mayor = b
    if c > mayor: mayor = c
    return mayor
a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))
num_Mayor = maximo(a, b, c)
print(f"Numero Mayor: {num_Mayor}")

#Ejercicio 3 - Funcion es_biciesto(año)
#Entender el probema 
    #Entrada: Leer el año
    #Proceso: Si el año es divisible para 400 y su residuo es 0 entonces es biciesto
    #         en cambio si el año es divisible para 100     biciesto = false
    #         Si el año es divisible para 4 y su residuo es 0   biciesto = true
    #Salida: Mostrar True o false
#Bosquejar a mano 
    #def es_biciesto(año)
    #año = 2024
    #2024 % 400 == 0      return true
    #2024 % 100 == 0      return false
    #2024 % 4 == 0        return true
    #Salida: True
#Descubrir el patron
    #Condiciones donde saquemos el mood de los numeros y si se cumple sera verdadero o falso
#Escribir el codigo
def es_biciesto(anio):
    if anio % 400 == 0: 
        return True
    if anio % 100 == 0: 
        return False
    if anio % 4 == 0: 
        return True
    return False
anio = int(input("Escribe el año: "))
biciesto = es_biciesto(anio)
print(biciesto)

#Ejercicio 4 - Funcion Factorial y combinatoria
#Entender el problema 
    #Entrada: Leer n y k
    #Proceso: Calcular el factorial de n
    #         Calcular el factorial de k
    #         Calcular el factorial de n - k
    #         Utilizar la funcion factorial para reutilizar
    #         el mismo proceso
    #         Dividir el factorial de n entre el factorial
    #         de k multiplicado por el factorial de n - k
    #Salida: Mostrar el resultado de la combinatoria
#Bosquejar a mano
    # n = 5
    # k = 2
    # Factorial de 5:
    # 1 * 2 * 3 * 4 * 5 = 120
    # Factorial de 2:
    # 1 * 2 = 2
    # n - k:
    # 5 - 2 = 3
    # Factorial de 3:
    # 1 * 2 * 3 = 6
    # Combinatoria:
    # 5! / (2! * 3!)
    # 120 / (2 * 6)
    # 120 / 12
    # Resultado: 10
#Descubrir el patron
    # Utilizamos una funcion para calcular el factorial de cualquier numero
    # Reutilizamos la funcion factorial para calcular    n!, k! y (n - k)!
    # Aplicamos la formula de la combinatoria:  n! / (k! * (n-k)!)
#Escribir el codigo 
def factorial(n):
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    return fact
def combinatoria(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k))
n = int(input("Ingrese un numero: "))
k = int(input("Ingrese un numero: "))
resul = combinatoria(n, k)
print(resul)

#Ejercicio 5 - Calculadora modular
#Entender el problema 
    #Entrada: Leer la opcion y leer numero a y b 
    #Proceso: Crear funcion para cada operacion
    #         Comparar la opcion y dependiendo de cual es llama a la funcion correcta
    #         Hace el proceso matematico dependiendo de que operacion es: suma, resta, multiplicacion
    #Salida: Mostrar el resultado 
#Bosquejar a mano 
    #1. Suma 2. Resta 3. Multiplicacion 4. Division 
    # #opcion = 2  
    #a = 10 
    #b = 5 
    #Como la opcion es 2, se llama a la funcion resta 
    #resta = a - b 
    #resta = 10 - 5 
    #resta = 5 
    #Salida: 5 
    #Descubrir el patron 
    #Separamos cada operacion en una funcion diferente 
    #La opcion permite seleccionar la operacion que se desea realizar dependiendo de la opcion se llama a la funcion correspondiente 
    #Cada funcion recibe los numeros a y b y realiza #su respectiva operacion
#Escribir el codigo
def sumar(a, b): return a + b 
def restar(a, b): return a - b 
def multiplicar(a, b): return a * b 
def dividir(a, b): 
    if opcion == 0:
        return None
    return a / b 
while True:
    print(f"1.Sumar  2.Restar  3.Multiplicar  4.Dividir  5.Salir")
    opcion = int(input("Ingrese la opcion que desea: "))
    if opcion == 5:
        print("Saliendo...")
        break
    a = int(input("Ingrese el primer numero: "))
    b = int(input("Ingrese el segundo numero: "))
    if opcion == 1: resp = sumar(a, b)
    elif opcion == 2: resp = restar(a, b)
    elif opcion == 3: resp = multiplicar(a, b)
    elif opcion == 4: 
        resp = dividir(a, b)
        if resp is None:
            print(f"No se puede dividir entre cero")
            continue
    else:
        print("Opción inválida"); continue
    print(f"Resultado: {resp}")