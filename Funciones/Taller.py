#Ejercicio 1 - Funcion para calcular IVA y total
#Entender el problema 
    #Entrada: Leer el precio
    #Proceso: Calcular el IVA usando la funcion anterior
    #         y sumar el precio + IVA
    #Salida: Mostrar IVA y total
#Bosquejar a mano
    #def calcular_iva(precio)
    #    return precio * 0.15
    #def calcular_total(precio)
    #    iva = calcular_iva(precio)
    #    return precio + iva
    #total = calcular_total(80)
    #total = 80 + 12
    #total = 92
#Descubrir el patron 
    #Usamos una funcion dentro de otra para reutilizar
    #el calculo del IVA y obtener el precio total
#Escribir el codigo
def calcular_iva(precio):
    return precio * 0.15
def calcular_total(precio):
    iva = calcular_iva(precio)
    return precio + iva
precio = float(input("Precio: $"))
iva = calcular_iva(precio)
total = calcular_total(precio)
print(f"IVA de ${precio}: ${iva:.2f}")
print(f"Total de ${precio}: ${total:.2f}")

#Ejercicio 2 - Funcion es_primo(n) y contar primo
#Entender el problema 
    #Entrada: Leer numero a y b
    #Proceso: verificar si el rango de esos numeros es primo o no
    #         Si es primo retorna true sino falso
    #         luego en la siguiente funcion lo que hace es contar los true
    #         Todo esto debe de ir dentro de dos funcion
    #Salida: Mostrar true o false
#Bosquejar a mano
    #es_primo(7)   devuelve True
    #es_primo(2)   devuelve False
    #si es true entonces contador suma 1
    #Salida: Mostrar la cantidad de primos
#Descubrir el patron
    #Usamos bool para que retorne cuando es primo y cuando no
    #La funcion nos va a permitir reutilizar el mismo ejercicio
    #En la siguiente funcion sumamos todos los los valores retornados con true
#Escribir el codigo
def es_primo(num):
    if num < 2:
        return False
    else:
        for i in range(2, num // 2 + 1):
            if num % i == 0:
                return False
        return True
def contar_primos(a, b):
    contador = 0
    for i in range(a, b + 1):
        if es_primo(i):
            contador += 1
    return contador
a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el ultimo numero: "))
total = contar_primos(a, b)
print(f"Existen {total} numeros primos entre {a} y {b}")

#Ejercicio 3 - Numero narcisista
#Entender el problema 
    # Entrada: Leer el numero
    # Proceso: Separar cada digito del numero usando % 10
    #          y dividir entre 10 usando // para eliminarlo
    #          Contar la cantidad de digitos
    #          Elevar cada digito al numero de digitos
    #          Sumar los resultados y comparar con el numero original
    # Salida: Mostrar True si el numero es narcisista
    #         o False si no lo es
#Bosquejar a mano
    # numero = 153
    # 153 % 10 = 3
    # 153 // 10 = 15
    # 15 % 10 = 5
    # 15 // 10 = 1
    # 1 % 10 = 1
    # 1 // 10 = 0
    # digitos = [3, 5, 1]
    # contador = 3
    # 3 ** 3 = 27
    # 5 ** 3 = 125
    # 1 ** 3 = 1
    # suma = 27 + 125 + 1
    # suma = 153
    # 153 == 153
    # Salida: True
#Descubrir el patron
    # Obtenemos el ultimo digito usando %
    # Dividimos el numero entre 10 usando //
    # Guardamos cada digito en un arreglo
    # Contamos la cantidad de digitos
    # Elevamos cada digito al contador
    # Sumamos los resultados
    # Comparamos la suma con el numero original
#Escribir el codigo
def sumar_digitos(numero):
    contador = 0
    digitos = []
    residuo = 0
    while numero > 0:
        residuo = numero % 10
        digitos.append(residuo)
        numero = numero // 10
        contador += 1
    return contador, digitos
def es_narcisista(n):
    contador, digitos = sumar_digitos(n)
    suma = 0
    for digito in digitos:
        suma += digito ** contador
    if suma == n:
        return True
    else:
        return False
numero = int(input("Ingrese el numero: "))
sumar = es_narcisista(numero)
print(sumar)

#Ejercicio 4 - Menu modular con funciones 
#Entender el problema 
    #Entrada: Leer numero de opciones 
    #Proceso: Para cada opcion creamos la funcion 
    #Salida: Mostrar resultado de opcion
#Bosquejar a mano 
    #funcion saludar    pide nombre y muestra saluda
    #Funcion despedir    pide nombre y muesra despedida
    #menu        muestra las opciones y llama a la funcion correcta 
#Descubrir el patron
    #Separar las opciones por funciones para hacerlo mantenible 
    #cada funcion hace una cosa donde tenemos una condicion que compara las ocpciones y las muestra segun la opcion 
#Escribir el codigo
def suma():
    suma = num1 + num2
    print(suma)
def resta():
    resta = num1 - num2
    print(resta)
def multiplicacion():
    multiplicacion = num1 * num2
    print(multiplicacion)
def division():
    division = num1 / num2
    print(division)
def menu():
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    opcion = int(input("Ingrese la opcion que desea: "))
    return opcion
def calcular(opcion):
    if opcion == 1:
        suma()
    elif opcion == 2:
        resta()
    elif opcion == 3:
        multiplicacion()
    elif opcion == 4:
        division()
    else:
        print("Opcion incorrecta")
num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese un numero: "))
opcion = menu()
calcular(opcion)