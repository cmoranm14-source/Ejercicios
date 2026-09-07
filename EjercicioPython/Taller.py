#Ejericio 1 - Saludo personalizado 

#Entender el problema 
    #Entrada: Leer nombre(input), leer edad
    #Proceso: Concatenar "Hola" + nombre + edad
    #Salida: Mostar el saludo completo(print)

#Bosquejo a mano
    #nombre = "Carlos"
    #edad = 19
    #Salida: Hola, bienvenido Carlos. Tienes 19 años.

#Descubrir el patron 
    #El primer valor de entrada es "nombre" como es str usamos input
    #El segundo valor de entrada es "edad" como es entero usamos int

#Escribir codigo

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad. "))
print(f"Hola, bienvenido {nombre}. Tienes {edad} años.")


#Ejercicio 2 - Promedio tres notas

#Entender el problema 
    #Entrada: Leer nota_1, nota_2 y nota_3
    #Proceso: Sumar las tres notas y dividirla para 3. Ejemplo: (10+9+8)/3
    #Salida: Mostrar el promedio del estudiante

#Bosquejo a mano
    #nota_1 = 10, nota_2 = 9, nota_3 = 9
    #Paso1: Sumar     10 + 9 + 9 = 28
    #Paso 2: Dividir  28/3 = 9.33
    #Salida: Promedio: 9.33

#Descubrir el patron
    #Como los tres valores son notas pueden llegar a ser decimal, usamos float
    #Para este proceso primero se debe de sumar luego dividir y para respetar el orden colocamos parentesis

#Escribir el codigo

nota_1 = float(input("Ingrese nota 1: "))
nota_2 = float(input("Ingrese nota 2: "))
nota_3 = float(input("Ingrese nota 3: "))

promedio = (nota_1 + nota_2 + nota_3)/3

print(f"Promedio: {promedio:.2f}")

#Ejercicio 3 - Area y perimetro de un rectangulo 

#Entender el problema 
    #Entrada: Leer base, leer altura 
    #Proceso: Calcular area multiplicando base y altura
    #         Calcular perimetro sumando la base y altura para ñiegp multiplicar por 2 
    #Salida: Mostrar el area y perimetro del rectangulo 

#Boquejo a mano
    #base = 10, altura = 9
    #Paso1: Calcular area        10 * 9 = 90
    #Paso2: Calcular perimetro   2 * (10 + 9) = 38
    #Salida: Area: 90      Perimetro: 38

#Descubrir el patron
    #Los valores de entrada pueden ser decimal usamos float 

#Escribir el codigo 
base = float(input("Ingrese la base de su rectangulo: "))
altura = float(input("Ingrese la altura de su rectangulo: "))

area = base * altura
perimetro = 2 * (base + altura)
print(f"'Area': {area:.2f}")
print(f"'Perimetro': {perimetro:.2f}")