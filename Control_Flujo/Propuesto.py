#Ejercicio 1 - Tabla de multiplicar
#Entender el problema
    #Entrada: Leer numero 
    #Proceso: multiplicar el numero por 1,2,3... hasta 12
    #Salida: Mostrar cada respuesta de la multiplicacion
#Bosquejar a mano 
    #numero = 8
    #8 x 1 = 8
    #8 x 2 = 16
    #8 x 3 = 24
    #8 x 4 = 32
    #8 x 5 = 40
    #8 x 6 = 48
    #8 x 7 = 56
    #8 x 8 = 64
    #8 x 9 = 72
#Descubrir el patron
    #Usamos un for range para recorrer los numero 
    #multiplicamos el numero con el valor que va recorriendo 
#Escribir el codigo
numero = int(input(f"Ingrese un numero: "))
tabla = 1
for i in range(1,13):
    tabla = numero * i
    print(f"{numero} x {i} = {tabla}")

# Ejercicio 2 - Contar digitos de un numero
# Entender el problema
    # Entrada: Leer el numero
    # Proceso: Dividir el numero entre 10 para ir eliminando
    #          un digito en cada vuelta
    #          Contar cada vez que eliminamos un digito
    # Salida: Mostrar la cantidad de digitos
# Bosquejar a mano
    # numero = 12345
    # 12345 // 10 = 1234   contador = 1
    # 1234  // 10 = 123    contador = 2
    # 123   // 10 = 12     contador = 3
    # 12    // 10 = 1      contador = 4
    # 1     // 10 = 0      contador = 5
    # Salida: Cantidad de digitos: 5
# Descubrir el patron
    # Dividimos el numero entre 10 usando //
    # Cada division elimina un digito
    # Aumentamos el contador en cada vuelta
    # El ciclo termina cuando el numero llega a 0
# Escribir el codigo
numero = int(input("Ingrese el numero: "))
contador = 0
while numero > 0:
    numero = numero // 10
    contador += 1
print(f"Cantidad de digitos: {contador}")

#Ejercicio 3 - Suma de pares e impares 
#Entender el problema 
    #Entrada: Leer n numeros, leer los numeros 
    #Proceso: Divide los numeros y verifica si son pares o impares 
    #         Escoge los numeros que son pares y los suma 
    #         Escoge los numeros que son impares y los suma 
    #Salida: Mostrar la suma de pares y la suma de impares
#Bosquejar a mano
    #n = 5
    #numeros = 4 7 2 9 6      Se va leyendo cada numero luego dentro de un for  
    #4 % 2 == 0     Par = 4
    #7 % 2 == 0     Impar = 7
    #2 % 2 == 0     Par = 4 + 2 = 6
    #9 % 2 == 0     Impar = 7 + 9 = 16
    #6 % 2 == 0     Par = 6 + 6 = 12
    #Salida: Suma Pares: 12
    #        Suma Impares: 16
#Descubrir el patron 
    #Recorrer con un for la cantidad de numeros para luego ingresar uno por uno 
    #Sacar el residuo y verificar cual es impar y par para irlos sumando 
#Escribir el codigo 
n = int(input("Ingrese la cantidad de numeros: "))
Impar = 0
Par = 0
for i in range(1, n + 1):
    numero = int(input(f"Ingrese numero {i}: "))
    if numero % 2 == 0:
        Par += numero
    else:
        Impar += numero
print(f"Suma pares: {Par}")
print(f"Suma impares: {Impar}")

#Ejercicio 4 - Validar entrada(bucle centinela)
#Entender el problema 
    #Entrada: Leer la edad 
    #Proceso: validar que la edad sea mayor que 0  menor que 120
    #         Solo acepta el valor si esta en ese rango
    #Salida: Mostrar la edad valida 
#Bosquejar a mano 
    #edad = 35
    #si 35 > 0 y 35 < 120   edad valida
    #sino vuelve a pedir el dato 
#Descubrir el patron
    #Usamos while true para validar entradas 
    #Si la condicion se cumple termianmos el proceso con un break
#Escribir el codigo
edad = int(input(f"Ingrese la edad: "))
while True:
    if edad > 0 and edad <= 120:
        print(f"Edad valida: {edad}")
        break
    else:
        edad = int(input(f"Ingrese la edad: "))

#Ejercicio 5 - Adivina el numero
#Entender el problema 
    #Entrada: Leer el numero que ingresa el usuario, crear una variable secreta donde tendra random para que tengo sus propios valores al azar 
    #Proceso:Valida si el numero esta cerca y va presentandosi es mayor o menor 
    #         Tambien debe de contar cuantos intentos realizo el estudiante para adivinar
    #Salida: Mostrar que ese es el numero y las veces que lo intento
#Bosquejar a mano
    #Secreto = 45
    #Usuario = 15
    #45 == 15   no   cuenta un intento 1
    #El numero secreto es mayor
    #Usuario = 40
    #45 == 40   no   cuenta otro intento 1 + 1 = 2
    #El numero secreto es mayor
    #Usuario = 45
    #45 == 45    si 
    #Salida: Correcto, intento 2 veces
#Descubrir el patron 
    #Usamos import random para que luego en secreto le ponemos random.randing y haga numeros al azar
    #Comparamos cada uno de los valores con los que ingresa el usuario
    #Contamos las veces que va intentando el usuario
#Escribir el codigo
import random 
secreto = random.randint(1,101)
contador = 0
while True:
    usuario = int(input("Adivina el numero: "))
    contador += 1
    if secreto == usuario:
        print(f"Correcto, intentaste {contador} veces")
        break
    elif secreto > usuario:
        print(f"El numero secreto es mayor")
    else: 
        print(f"El numero secreto es menor")
    
#Ejercicio 6 - Serie Fibonacci
#Entender el problema
    #Entrada: Leer numero
    #Proceso: Suma el numero anterior con el nuevo para obtener el valor
    #Salida: Mostrar todas las suma de los valores 
#Bosquejar a mano
    #numero = 8
    #0 + 0 = 0
    #0 + 1 = 1
    #1 + 1 = 2
    #1 + 2 = 3
    #2 + 3 = 5
    #3 + 5 = 8
    #5 + 8 = 13
#Descurbir el patron
    #le damos valor a cada variable para hacer la suma a, b = b, a + b
#Escribir el codigo
numero = int(input("Ingrese un numero: "))
a, b = 0, 1
for _ in range(numero):
    print(a, end= " ")
    a, b = b, a + b
