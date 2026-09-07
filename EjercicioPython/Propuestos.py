
#Ejercicio 1 - Convertir grados Celsius a Fahrenheit

#Entender el problema 
    #Entrada: Leer grados Celius 
    #Proceso: Multiplicar grado Celsius por 9/2 y luego sumarle 32
    #Salida: Mostrar Fahrenheit

#Bosquejo a mano
    #celsius = 9.5
    #Paso1: multiplicar   9.5 * 9/5 = 17.1
    #Paso2: sumar  17.1 + 32 = 49.1
    #Salida: Fahrenheit: 49.1

#Descubrir el patron
    #Como los grados pueden ser decimal usamos float
    #En esta operacion primero se debe multiplicar y luego sumar

#Escribir el codigo
celsius = float(input("Ingrese Temperatura en °C: "))
fahrenheit = celsius * 9/5 + 32
print(f"Fahrenheit: {fahrenheit:.2f} °F")

#Ejercicio 2: Segundos a horas, minutos y segundos

#Entender el problema 
    #Entrada: Leer el total de segundos 
    #Proceso: Dividir en total para 3600 que son los total de segundos en una hora
    #         Calcular el residuo del total con 3600
    #         Luego de tener el residuo dividimos para los segundos que tiene un minuto que es 60
    #         Para los segundos calculamos el residuo, para el residuo que ya teniamos 
    #Salida: Total de la hora

#Bosquejo a mano 
    #total = 3725
    #Paso1:  Dividir    3725 // 3600 = 1    Se coloca dos / para que el resultado quede entero y no con decimal 
    #Paso2:  Residuo    3725 % 3600 = 125 
    #Paso3:  Dividir    125 // 60 = 2
    #Paso4:  Residuo    125 % 60 = 5
    #Salida:  1:02:05

#Descubrir el patron 
    #Los segundos que se van a ingresar deben ser enteros por eso usamos int 
    #Para calcular vamos a usar signos de operaciones como mood (%) o // que nos servira para obtener resultados enteros

#Escribir codigo

total = int(input("Ingrese el total de segundos: "))
hora = total // 3600
resto = total % 3600
minutos = resto // 60
segundos = resto % 60

print(f"{hora}:{minutos:02d}:{segundos:02d}")

#Ejercicio 3: Intercambiar dos variables

#Entender el problema 
    #Entrada: Leer a y leer b 
    #Proceso: Igualar variables para cambiar los valores 
    #Salida: Mostrar las variables con sus nuevos valores

#Bosquejo a mano 
    #a = 10, b= 9
    #a, b = b, a
    #10, 9 = 10, 9 
    #Salida: a = 9 ; b = 10

#Descubrir el patron 
    #como se van a ingresar numeros estos deben de ser entenros (int)
    #Vamos a igualar las variables para que cambien sus valores

#Escribir codigo
a = int(input("a: "))
b = int(input("b: "))
a, b = b, a
print(f"a = {a}; b = {b}")

#Ejercicio 4: Calcular el Iva 15%

#Entender el problema 
    #Entrada: Leer el precio del producto 
    #Proceso: Multiplicar el precio por el 15% (0.15)
    #         Sumar el precio con el total que salio del iva
    #Salida: Mostrar el total de producto con iva 

#Bosquejar a mano
    #precio = 100
    #Paso 1:  100 * 0.15 = 15
    #Paso 2:  100 + 15 = 115
    #Salida: Iva: 15; Total: 115

#Descubrir el patron 
    #Como vamos a leer una cantidad y es precio tambien puede llegar a ser decimal usamos float
    #Vamos a cacular el total primero multiplicando y despues sumando la cantidad

#Escribir el codigo 
precio = float(input("Ingresa el precio sin Iva: "))
iva = precio * 0.15
total = precio + iva
print(f"Iva: {iva:.2f}")
print(f"Total: {total:.2f}")