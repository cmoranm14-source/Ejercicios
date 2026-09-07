#Ejercicio 1 - Suma de digitos de un numero de 3 cifras
#Entender el problema 
    #Entrada: Leer numero de tres cifras
    #Proceso: Sacar las centenas 
    #         Para obtener decena y unidad 
    #         Luego de separar los numeros los sumanos cada uno
    #Salida: Mostrar suma de numeros 

#Bosquejo a mano 
    #num = 435
    #Paso 1:  435 // 100 = 4
    #Paso 2:  (435 // 10) % 10 = 3
    #Paso 3: 4365 % 10 = 5
    #Paso 4:  4 + 3 + 5 
    #Salida: 12 

#Encontrar el patron 
    #El numero debe ser entero usamos int al leer 
    #Debemos separar los digitos diviendo y sacando el residuo para luego sumarlos

#Escrirbir el codigo 
num = int(input("Número de 3 cifras: "))

centenas = num // 100
decenas = (num // 10) % 10
unidades = num % 10

suma = centenas + decenas + unidades
print(f"Suma: {suma}")

#Ejercicio 2 - Convertir minutos da hora y minutos 
#Entender el problema 
    #Entrada: Leer minutos total
    #Proceso: Para obtener la hora dividimos el total con 60 y obtener solo los valores enteros 
    #         Para los minutos sacamos el residuo del total
    #Salida: Mostrar la hora y minutos 

#Bosquejar a mano 
    #total = 135
    #Paso1: 135 // 60 = 2 
    #Paso 2: 135 % 60 = 15
    #Salida: 2 horas 15 minutos 


#Encontrar el patron

#Escribir el codigo 
total = int(input("Minutos totales: "))

horas = total // 60
mins = total % 60

print(f"{horas} horas {mins} minutos")

#Ejercicio 3 - Indice de masa corporal 
#Entender el problema 
    #Entrada: Leer peso, leer estatura
    #Proceso: la estatura sobre 2 y luego el resultado de eso dividirlo para el peso
    #Salida: Mostrar el IMC
#Bosquejar a mano 
    #peso = 70, estatura = 1.75
    #Paso 1: 1.75 ** 2 = 3.062
    #Paso 2: 70 / 3.062
    #Salida: 22.86

#Encontrar el patron 
    #Para leer el peso y la estatura usamos float ya que puede ser numero decimal 
    #Usamos operadores matematicos para calcular el imc (/) y tambien (**)
#Escribir a mano 
peso = float(input("Peso (kg): "))
estatura = float(input("Estatura (m): "))

imc = peso / (estatura ** 2)
print(f"IMC: {imc:.2f}")

#Ejercicio 4 - Redondeo por cifra decimal 
#Entender el problema
    #Entrada: Leer numero, leer decimales 
    #Proceso: Redondear los numeros en los enteros que esten mas cerca
    #Salida: Mostrar numeros redondeados

#Bosquejar a mano
    #num = 3.14159 , dec = 2
    #Paso 1: Ver la cantidad de decimal que se quiere en este caso son 2
    #Paso 2: round(3.14159, 2) = 3.14
    #Salida: 3.14


#Encontrar el patron
    #Para el numero pueden ser dicimal pero para cantidad de decimal que se quiere debe ser entero 
    #Usamos round para redondear los numeros de una forma mas sencilla

#Escribir codigo
num = float(input("Número: "))
dec = int(input("Decimales: "))

resultado = round(num, dec)
print(resultado)

#Ejercicio 5 -  Descuento por cantidad
#Entender el problema 
    #Entrada: PRECIO = 12, leer cantidad
    #Proceso: Usamos condiciones para dependiendo la cantidad aplicar el descuento
    #         Luego sacamos un subtotal multiplicando el precio por la cantidad
    #         Luego calculamos el total con el descuento 
    #Salida: Mostrar el precio unitario 
    #        Mostrar el descuento
    #        Mostrar el total

#Bosquejar a mano 
    #PRECIO = 12, cantidad = 12
    #12 >= 10 decuento de 0.15
    #12 >= 5 descuento de 0.05
    #sino descuento de 0
    #Paso 1: 12 * 12 = 144
    #Paso 2: 144 * (1 - 0.15) = 122.4  es descuento es de 0.15 porque la cantidad es mayor de 10
    #Salida: Precio unitario: 12
    #        Descuento = 15%
    #        Total: 122.40

#Encontrar el patron 
    #Colocar la variable PRECIO en mayuscula ya que sera una constante el precio siempre debe ser el mismo
    #Usar condiciones para que sepueda aplicar el descuento segun la cantidad
    #Usar operaciones para obtener el descuento
#Escribir el codigo 
PRECIO = 12
cant = int(input("Cantidad: "))

if cant >= 10:
    descuento = 0.15
elif cant >= 5:
    descuento = 0.05
else:
    descuento = 0

subtotal = PRECIO * cant
total = subtotal * (1 - descuento)

print(f"Precio unitario: ${PRECIO}")
print(f"Descuento: {int(descuento*100)}%")
print(f"Total: ${total:.2f}")