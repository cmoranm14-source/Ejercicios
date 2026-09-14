#Ejercicio 1 - Contar vocales en una cadena
#Entender el problema 
    #Entrada: Leer una frase
    #Proceso: Convertir la frase a minusculas
    #         Recorrer cada caracter y comprobar si es una vocal
    #         usando un set con las vocales
    #         Contar las vocales encontradas
    #Salida: Mostrar la cantidad de vocales
#Bosquejar a mano
    # frase = "Hola Mundo"
    # frase.lower() = "hola mundo"
    # vocales = {'a', 'e', 'i', 'o', 'u'}
    # h -> no
    # o -> vocal, contador = 1
    # l -> no
    # a -> vocal, contador = 2
    # m -> no
    # u -> vocal, contador = 3
    # n -> no
    # d -> no
    # o -> vocal, contador = 4
    # Salida: 4 vocales
#Descubrir el patron
    # Convertimos la frase a minusculas con .lower()
    # Usamos un set para guardar las vocales
    # Recorremos la frase caracter por caracter
    # Si el caracter pertenece al set, aumentamos el contador
#Escribir el codigo 
def contar_vocales(frase):
    contador = 0
    vocales = {"a", "e", "i", "o", "u"}
    for i in frase:
        if i in vocales:
            contador += 1
    return contador
frase = input("Ingrese una frase: ").lower()
total_vocal = contar_vocales(frase)
print(f"{total_vocal} vocales")

#Ejercicio 2 - Promedio y maximo de una lista de notas
#Entender el problema
    #Entrada: Usar una lista fija de notas
    #Proceso: Calcular el promedio, obtener la nota maxima y obtener la nota minima
    #Salida: Mostrar promedio, maximo y minimo con 2 decimales
#Bosquejar a mano
    # notas = [7, 8.5, 6, 9, 10, 5.5]
    # promedio = 46 / 6
    # promedio = 7.67
    # maximo = 10
    # minimo = 5.5
    # Salida:  Promedio: 7.67
    #          Maximo: 10.00
    #          Minimo: 5.50
#Descubrir el patron
    # Usamos sum() para sumar todas las notas
    # Usamos len() para conocer la cantidad de notas
    # Usamos max() para obtener la nota mas alta
    # Usamos min() para obtener la nota mas baja
#Escribir el codigo
def promedio(notas):
    suma = 0
    for nota in notas:
        suma += nota
    return suma
def maximo(notas):
    Mayor = notas[0]
    for nota in notas:
        if nota > Mayor:
            Mayor = nota
    return Mayor
def minimo(notas):
    Menor = notas[0]
    for nota in notas:
        if nota < Menor:
            Menor = nota
    return Menor
notas = [7, 8.5, 6, 9, 10, 5.5]
prom = promedio(notas)/len(notas)
mayor = maximo(notas)
menor = minimo(notas)
print(f"El promedio es: {prom:.2f}")
print(f"Mayor: {mayor:.2f}")
print(f"Menor: {menor:.2f}")

#Ejercicio 3 - Eliminar duplicados manteniendo el orden 
#Entender el problema
    #Entrada: Usar una lista con elementos repetidos
    #Proceso: Recorrer la lista y guardar los elementos que no se hayan visto
    #         usando un set auxiliar para comprobar duplicados
    #Salida: Mostrar una nueva lista sin duplicados respetando el orden
#Bosquejar a mano
    # lista = ["a", "b", "a", "c", "b", "d"]
    # vistos = set()
    # nueva = []
    # "a" -> no está en vistos -> agregar
    # "b" -> no está en vistos -> agregar
    # "a" -> ya está -> no agregar
    # "c" -> no está en vistos -> agregar
    # "b" -> ya está -> no agregar
    # "d" -> no está en vistos -> agregar
    # Salida: ["a", "b", "c", "d"]
#Descubrir el patron
    # Creamos un set para guardar los elementos ya vistos
    # Creamos una lista nueva para guardar los elementos sin duplicados
    # Recorremos la lista original
    # Si el elemento no está en vistos, lo agregamos a las dos estructuras
    # De esta forma se mantiene el orden de la primera aparición
#Escribir el codigo 
def elim_duplicados(datos):
    vistos = set()
    resultado = []
    for x in datos:
        if x not in vistos:
            vistos.add(x)
            resultado.append(x)
    return resultado
datos = ["a", "b", "a", "c", "b", "d"]
Duplicado = elim_duplicados(datos)
print(Duplicado)

#Ejercicio 4 - Contar frecuencia de palabras
#Entender el problema
    #Entrada: Leer un texto
    #Proceso: Convertir el texto a minusculas y separar las palabras
    #         Contar cuantas veces aparece cada palabra usando un diccionario
    #         Encontrar la palabra que mas se repite
    #Salida: Mostrar el diccionario y la palabra mas repetida
#Bosquejar a mano
    # texto = "El perro y el gato y el perro"
    # texto.lower().split()
    # ["el", "perro", "y", "el", "gato", "y", "el", "perro"]
    # el = 3
    # perro = 2
    # y = 2
    # gato = 1
    # Más repetida: "el" (3 veces)
#Descubrir el patron
    # Convertimos el texto a minusculas con .lower()
    # Separamos las palabras con .split()
    # Usamos un diccionario para guardar la frecuencia
    # Usamos .get() para acumular las repeticiones
#Escribir el codigo 
def frecuencia_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    print(conteo)
    mas = max(conteo, key=conteo.get)
    print(f"Más repetida: '{mas}' ({conteo[mas]} veces)")
texto = "El perro y el gato y el perro"
frecuencia = frecuencia_palabras(texto)

