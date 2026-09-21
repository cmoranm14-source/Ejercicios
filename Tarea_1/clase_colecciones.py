#Ejercicio 0: Numeros primos 
#Entender el problema
    #Entrada: Recibir uno o varios números
    #Proceso: Revisar si cada número es mayor o igual a 2
    #         Comprobar si tiene divisores exactos
    #         Guardar los números que sean primos
    #Salida: Mostrar los números primos y la cantidad de números verificados
#Bosquejar a mano
    # numeros = [2, 3, 4, 5]
    # 2 -> primo
    # 3 -> primo
    # 4 -> 4 % 2 = 0 -> no es primo
    # 5 -> primo
    # primos = [2, 3, 5]
    # cantidad_verificados = 4
#Descubrir el patrón
    # Creamos una clase para trabajar con los números
    # Usamos una lista para guardar el historial de números verificados
    # Recorremos cada número recibido
    # Si el número es menor que 2, no es primo
    # Si es divisible exactamente entre otro número, no es primo
    # Si no tiene divisores, es primo
    # Guardamos los números primos verificados en una lista
    # Usamos len() para conocer la cantidad de números verificados
class NumeroPrimo:
    primos_verficados=[]
    def __init__(self):
        self.historial=[]
    def es_primo(self,numero):
        self.historial.append(numero)
        primo=True
        if numero < 2:
            primo=False
        else:
            for i in range(2,numero):
                if numero % i == 0:
                    primo=False
                    break
        return primo
    def primos_en_rango(self,*args):
        primos=[]
        for num in args:
            if self.es_primo(num)==True:
                primos.append(num)
                NumeroPrimo.primos_verficados.append(num)
        return primos        
    def cantidad_verificados(self):
        return len(self.historial)
    
#Ejercicio 1 - Validador de notas con promedio
#Entender el problema
    #Entrada: Recibir varias notas
    #Proceso: Revisar si cada nota está entre 0 y 100
    #         Guardar solamente las notas válidas
    #         Calcular el promedio de las notas guardadas
    #Salida: Mostrar las notas válidas y el promedio
#Bosquejar a mano
    # notas = [85, 92, 110, 78, -5, 88]
    # 85 -> válida -> guardar
    # 92 -> válida -> guardar
    # 110 -> no válida -> no guardar
    # 78 -> válida -> guardar
    # -5 -> no válida -> no guardar
    # 88 -> válida -> guardar
    # notas_validas = [85, 92, 78, 88]
    # suma = 85 + 92 + 78 + 88 = 343
    # promedio = 343 / 4 = 85.75
#Descubrir el patrón
    # Creamos una clase para controlar las notas
    # Usamos una lista para guardar las notas válidas
    # Recorremos cada nota y la validamos
    # Si es válida, la agregamos a la lista
    # Recorremos la lista para calcular la suma
    # Dividimos la suma para la cantidad de notas
#Escribir el código
class Calificador:
    def __init__(self):
        self.notas_validas = []
    def validar_nota(self, nota):
        if 0 <= nota <= 100:
            return True
        else:
            return False
    def cargar_notas(self, *args):
        for nota in args:
            if self.validar_nota(nota):
                self.notas_validas.append(nota)
        return self.notas_validas
    def promedio(self):
        suma = 0
        for i in self.notas_validas:
            suma += i
        promedio = suma / len(self.notas_validas) 
        return promedio    
calificador = Calificador()
nota = (85, 92, 110, 78, -5, 88)
calificador.cargar_notas(*nota)
notas = calificador.cargar_notas()
prom = calificador.promedio()
print(f"Notas validas: {notas}")
print(f"Promedio: {prom}")

#Ejercicio 2 - Contador de palabras únicas
#Entender el problema
    #Entrada: Recibir varias palabras
    #Proceso: Revisar cada palabra y evitar duplicados
    #         Guardar únicamente las palabras que no se repitan
    #Salida: Mostrar la cantidad de palabras únicas
#Bosquejar a mano
    # palabras = ("hola", "mundo", "hola")
    # hola -> no existe -> guardar
    # mundo -> no existe -> guardar
    # hola -> ya existe -> no guardar
    # palabras_unicas = {"hola", "mundo"}
    # cantidad = 2
#Descubrir el patrón
    # Usamos un set para almacenar palabras sin duplicados
    # Antes de guardar una palabra revisamos si ya existe
    # Usamos add() para agregar una palabra al set
    # Recorremos todas las palabras recibidas
    # len() permite conocer cuántas palabras únicas hay
#Escribir el código

class AnalizadorTexto:
    def __init__(self):
        self.palabras_unicas = set()
        self.palabras = []
    def agregar_palabra(self, palabra):
        if palabra not in self.palabras_unicas:
            self.palabras_unicas.add(palabra)
            self.palabras.append(palabra)
    def contar_palabras(self):
        return len(self.palabras_unicas)
    def agregar_multiples(self, *args):
        for palabra in args:
            self.agregar_palabra(palabra)
analizador_texto = AnalizadorTexto()
palabra = ("hola","mundo","hola")
analizador_texto.agregar_multiples(*palabra)
contar = analizador_texto.contar_palabras()
print(f"{contar}")

#Ejercicio 3 - Gestor de compras con totales
#Entender el problema
    #Entrada: Recibir nombres de productos y sus precios
    #Proceso: Guardar cada producto con su precio
    #         Sumar los precios
    #         Buscar productos dentro de un rango de precio
    #Salida: Mostrar el total y los productos encontrados
#Bosquejar a mano
    # pan = 2.50
    # leche = 3.00
    # suma = 2.50 + 3.00 = 5.50
    # rango = 2.00 a 4.00
    # pan -> está dentro del rango
    # leche -> está dentro del rango
#Descubrir el patrón
    # Usamos un diccionario para guardar producto y precio
    # El nombre del producto funciona como clave
    # El precio funciona como valor
    # Recorremos los valores para calcular el total
    # Recorremos los productos y comparamos sus precios con el rango
#Escribir el código
class CarroCompras:
    def __init__(self):
        self.articulos = {}
    def agregar_articulo(self, nombre, precio):
        self.articulos[nombre] = precio
    def total_carrito(self):
        suma = 0
        for precio in self.articulos.values():
            suma += precio
        return suma
    def articulos_por_rango(self, precio_min, precio_max):
        lista_filtrada = []
        for articulo in self.articulos.items():
            precio = articulo[1]
            if precio_min <= precio <= precio_max:
                lista_filtrada.append(articulo)
        return lista_filtrada
carrocompra = CarroCompras()
carrocompra.agregar_articulo("pan", 2.50)
carrocompra.agregar_articulo("leche", 3.00)
total = carrocompra.total_carrito()
print(f"El total es: {total:.2f}")

#Ejercicio 4 - Inversor de secuencias
#Entender el problema
    #Entrada: Recibir una lista
    #Proceso: Recorrer la lista desde el último elemento hasta el primero
    #         Guardar los elementos en una nueva lista
    #Salida: Mostrar la lista invertida
#Bosquejar a mano
    # lista = [1, 2, 3, 4]
    # empezamos desde el último elemento: 4
    # después: 3
    # después: 2
    # después: 1
    # resultado = [4, 3, 2, 1]
#Descubrir el patrón
    # Creamos una lista vacía para el resultado
    # Usamos len() para conocer la posición final
    # Recorremos las posiciones desde el final hasta el inicio
    # Agregamos cada elemento a la nueva lista
#Escribir el código
class InversorSecuencia:
    def invertir_lista(self, lista):
        lista_invertida = []
        for i in range(len(lista) - 1, -1, -1):
            lista_invertida.append(lista[i])
        return lista_invertida
    def invertir_multiples(self, *listas):
        resultado = {}
        for lista in listas:
            lista_invertida = self.invertir_lista(lista)
            resultado[tuple(lista)] = lista_invertida
        return resultado
inversor = InversorSecuencia()
print(inversor.invertir_lista([1,2,3]))

#Ejercicio 5 - Detector de números pares e impares
#Entender el problema
    #Entrada: Recibir varios números
    #Proceso: Revisar si cada número es par o impar
    #         Guardar los pares e impares en listas diferentes
    #Salida: Mostrar los pares, impares y sus cantidades
#Bosquejar a mano
    # numeros = [1, 2, 3, 4]
    # 1 -> impar
    # 2 -> par
    # 3 -> impar
    # 4 -> par
    # pares = [2, 4]
    # impares = [1, 3]
#Descubrir el patrón
    # Usamos el operador % para obtener el residuo
    # Si numero % 2 == 0, el número es par
    # Si el residuo es diferente de 0, es impar
    # Guardamos cada número en la lista correspondiente
#Escribir el código
class AnalizadorNumeros:
    def __init__(self):
        self.pares_impares = {}
        self.pares = []
        self.impares = []
    def es_par(self, numero):
        return numero % 2 == 0
    def separar(self, *numeros):
        for numero in numeros:
            if self.es_par(numero):
                self.pares.append(numero)
            else: 
                self.impares.append(numero)
        return{
            "pares": self.pares,
            "impares": self.impares
        }
    def cantidad_pares_impares(self):
        return len(self.pares), len(self.impares)
analizadornumero = AnalizadorNumeros()
print(analizadornumero.separar(1,2,3,4,5))
print(analizadornumero.cantidad_pares_impares())

#Ejercicio 6 - Estadísticas de temperatura
#Entender el problema
    #Entrada: Recibir varias temperaturas
    #Proceso: Guardar las temperaturas
    #         Encontrar la menor y la mayor
    #         Calcular el promedio
    #Salida: Mostrar temperatura mínima, máxima y promedio
#Bosquejar a mano
    # temperaturas = [20, 25, 30]
    # menor = 20
    # mayor = 30
    # suma = 20 + 25 + 30 = 75
    # promedio = 75 / 3 = 25
#Descubrir el patrón
    # Guardamos las temperaturas en una lista
    # Para encontrar la mínima recorremos y comparamos
    # Para encontrar la máxima recorremos y comparamos
    # Sumamos todas las temperaturas
    # Dividimos la suma para la cantidad de temperaturas
#Escribir el código
# Ejercicio - Estadísticas de temperatura

class GestorTemperatura:
    def __init__(self):
        self.temperaturas = []
    def registrar_temperatura(self, temp):
        self.temperaturas.append(temp)
    def minima(self):
        if len(self.temperaturas) == 0:
            return 0
        minima = self.temperaturas[0]
        for temp in self.temperaturas:
            if temp < minima:
                minima = temp
        return minima
    def maxima(self):
        if len(self.temperaturas) == 0:
            return 0
        maxima = self.temperaturas[0]
        for temp in self.temperaturas:
            if temp > maxima:
                maxima = temp
        return maxima
    def promedio(self):
        if len(self.temperaturas) == 0:
            return 0
        suma = 0
        for temp in self.temperaturas:
            suma += temp
        promedio = suma / len(self.temperaturas)
        return promedio
    def registrar_multiples(self, *temps):
        for temp in temps:
            self.registrar_temperatura(temp)
gestor = GestorTemperatura()
gestor.registrar_multiples(18, 25, 30, 15, 28, 22)
print("Temperaturas:", gestor.temperaturas)
print("Temperatura mínima:", gestor.minima())
print("Temperatura máxima:", gestor.maxima())
print("Temperatura promedio:", gestor.promedio())

#Ejercicio 7 - Mapeador de edades
#Entender el problema
    #Entrada: Recibir nombres y edades
    #Proceso: Guardar cada persona con su edad
    #         Buscar personas mayores o iguales a una edad determinada
    #         Calcular el promedio de edad
    #Salida: Mostrar las personas encontradas y el promedio
#Bosquejar a mano
    # Carlos = 20
    # Ana = 15
    # Pedro = 30
    # edad_minima = 18
    # Carlos -> pasa
    # Ana -> no pasa
    # Pedro -> pasa
    # mayores = [Carlos, Pedro]
#Descubrir el patrón
    # Usamos un diccionario para relacionar nombre y edad
    # Recorremos el diccionario con nombre y edad
    # Comparamos cada edad con la edad mínima
    # Guardamos los nombres que cumplen la condición
    # Sumamos las edades y dividimos para obtener el promedio
#Escribir el código
class GestorPersonas:
    def __init__(self):
        self.personas = {}
    def agregar_persona(self, nombre, edad):
        self.personas[nombre] = edad
    def personas_mayores(self, edad_minima):
        mayores = []
        for nombre, edad in self.personas.items():
            if edad >= edad_minima:
                mayores.append(nombre)
        return mayores
    def edad_promedio(self):
        if len(self.personas) == 0:
            return 0
        suma = 0
        for edad in self.personas.values():
            suma += edad
        promedio = suma / len(self.personas)
        return promedio
gestor = GestorPersonas()
gestor.agregar_persona("Carlos", 22)
gestor.agregar_persona("Ana", 30)
gestor.agregar_persona("Luis", 17)
gestor.agregar_persona("Maria", 25)
print("Personas:", gestor.personas)
print("Personas mayores o iguales a 25:", gestor.personas_mayores(25))
print("Edad promedio:", gestor.edad_promedio())

#Ejercicio 8 - Asignador de equipos
#Entender el problema
    #Entrada: Recibir equipos y jugadores
    #Proceso: Crear equipos
    #         Agregar jugadores a cada equipo
    #         Contar los jugadores de cada equipo
    #         Buscar el equipo con más jugadores
    #Salida: Mostrar el equipo con más jugadores
#Bosquejar a mano
    # Barcelona = [Juan, Pedro]
    # Emelec = [Luis, Carlos, Ana]
    # Barcelona -> 2 jugadores
    # Emelec -> 3 jugadores
    # mayor cantidad = 3
    # resultado = Emelec
#Descubrir el patrón
    # Usamos un diccionario para guardar los equipos
    # Cada equipo tiene una lista de jugadores
    # Usamos append() para agregar jugadores
    # Usamos len() para contar los jugadores
    # Comparamos las cantidades para encontrar la mayor
#Escribir el código
class Equipos:
    def __init__(self):
        self.equipos = {}
    def crear_equipo(self, nombre):
        self.equipos[nombre] = []
    def agregar_jugador(self, equipo, jugador):
        self.equipos[equipo].append(jugador)
    def equipo_mas_grande(self):
        equipo_mayor = ""
        cantidad_mayor = 0
        for equipo, jugadores in self.equipos.items():
            cantidad = len(jugadores)
            if cantidad > cantidad_mayor:
                cantidad_mayor = cantidad
                equipo_mayor = equipo
        return equipo_mayor
equipos = Equipos()
equipos.crear_equipo("Barcelona")
equipos.crear_equipo("Emelec")
equipos.agregar_jugador("Barcelona", "Juan")
equipos.agregar_jugador("Barcelona", "Pedro")
equipos.agregar_jugador("Emelec", "Luis")
equipos.agregar_jugador("Emelec", "Carlos")
equipos.agregar_jugador("Emelec", "Ana")
resultado = equipos.equipo_mas_grande()
print(f"Equipo con mas jugadores: {resultado}")

#Ejercicio 9 - Validar caracteres
#Entender el problema
    #Entrada: Recibir un texto
    #Proceso: Revisar cada carácter del texto
    #         Contar vocales, consonantes y dígitos
    #Salida: Mostrar las cantidades encontradas
#Bosquejar a mano
    # texto = "Hola123"
    # H -> consonante
    # o -> vocal
    # l -> consonante
    # a -> vocal
    # 1 -> dígito
    # 2 -> dígito
    # 3 -> dígito
    # vocales = 2
    # consonantes = 2
    # dígitos = 3
#Descubrir el patrón
    # Recorremos cada carácter del texto
    # Primero revisamos si es una vocal
    # Después revisamos si es un dígito
    # Después revisamos si es una letra
    # Si es letra y no es vocal, se considera consonante
    # Guardamos los resultados en un diccionario
#Escribir el código
# Ejercicio - Validador de caracteres

class AnalizadorString:
    def __init__(self):
        self.texto_mas_largo = ""
    def solo_vocales(self, letra):
        letra = letra.lower()
        if letra in "aeiou":
            return True
        return False
    def contar_por_tipo(self, texto):
        vocales = 0
        consonantes = 0
        digitos = 0
        for letra in texto:
            if self.solo_vocales(letra):
                vocales += 1
            elif letra.isdigit():
                digitos += 1
            elif letra.isalpha():
                consonantes += 1
        if len(texto) > len(self.texto_mas_largo):
            self.texto_mas_largo = texto
        resultado = {
            "vocales": vocales,
            "consonantes": consonantes,
            "digitos": digitos
        }
        return resultado
analizador = AnalizadorString()
print(analizador.contar_por_tipo("Hola123"))
print(analizador.contar_por_tipo("Python2026"))
print("Texto más largo:", analizador.texto_mas_largo)

#Ejercicio 10 - Gestor de tareas con prioridad
#Entender el problema
    #Entrada: Recibir descripción y prioridad de varias tareas
    #Proceso: Guardar las tareas
    #         Buscar las tareas con prioridad alta
    #         Eliminar una tarea por su descripción
    #Salida: Mostrar las tareas antes y después de eliminar
#Bosquejar a mano
    # tareas = [("Estudiar", "alta"), ("Jugar", "baja")]
    # Estudiar -> alta -> prioritaria
    # Jugar -> baja -> no prioritaria
    # prioritarias = [("Estudiar", "alta")]
    # eliminar "Jugar"
    # resultado = [("Estudiar", "alta")]
#Descubrir el patrón
    # Usamos una lista de tuplas para guardar las tareas
    # Cada tupla contiene descripción y prioridad
    # Recorremos la lista para buscar prioridad "alta"
    # Recorremos la lista para encontrar una descripción
    # Usamos remove() para eliminar la tarea encontrada
#Escribir el código
class Tareas:

    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, descripcion, prioridad):
        self.tareas.append((descripcion, prioridad))

    def tareas_prioritarias(self):
        prioritarias = []

        for tarea in self.tareas:
            if tarea[1] == "alta":
                prioritarias.append(tarea)

        return prioritarias

    def eliminar_completada(self, descripcion):
        for tarea in self.tareas:
            if tarea[0] == descripcion:
                self.tareas.remove(tarea)
                break


gestor = Tareas()

gestor.agregar_tarea("Estudiar Python", "alta")
gestor.agregar_tarea("Hacer ejercicio", "baja")
gestor.agregar_tarea("Entregar proyecto", "alta")
gestor.agregar_tarea("Ordenar habitación", "media")
print("Todas las tareas:", gestor.tareas)
print("Tareas prioritarias:", gestor.tareas_prioritarias())
gestor.eliminar_completada("Hacer ejercicio")
print("Tareas después de eliminar:", gestor.tareas)

#Ejercicio 11 - Contador de frecuencia
#Entender el problema
    #Entrada: Recibir varios elementos
    #Proceso: Contar cuántas veces aparece cada elemento
    #         Buscar cuál aparece con mayor frecuencia
    #Salida: Mostrar las frecuencias y el elemento más frecuente
#Bosquejar a mano
    # numeros = [1, 2, 1, 3, 1, 2]
    # 1 -> aparece 3 veces
    # 2 -> aparece 2 veces
    # 3 -> aparece 1 vez
    # elemento más frecuente = 1
#Descubrir el patrón
    # Usamos un diccionario para guardar las frecuencias
    # La clave representa el elemento
    # El valor representa cuántas veces aparece
    # Si el elemento existe, aumentamos su contador
    # Si no existe, lo creamos con valor 1
    # Recorremos las frecuencias para encontrar la mayor
#Escribir el código
class ContadorFrecuencia:
    def __init__(self):
        self.frecuencias = {}
    def agregar_elemento(self, elemento):
        if elemento in self.frecuencias:
            self.frecuencias[elemento] += 1
        else:
            self.frecuencias[elemento] = 1
    def elemento_mas_frecuente(self):
        elemento_mayor = None
        frecuencia_mayor = 0
        for elemento, frecuencia in self.frecuencias.items():
            if frecuencia > frecuencia_mayor:
                elemento_mayor = elemento
                frecuencia_mayor = frecuencia
        return elemento_mayor
    def frecuencia_elemento(self, elemento):
        return self.frecuencias.get(elemento, 0)
contador = ContadorFrecuencia()
contador.agregar_elemento("rojo")
contador.agregar_elemento("azul")
contador.agregar_elemento("rojo")
contador.agregar_elemento("verde")
contador.agregar_elemento("rojo")
contador.agregar_elemento("azul")
print("Frecuencias:", contador.frecuencias)
print("Elemento más frecuente:", contador.elemento_mas_frecuente())
print("Frecuencia de rojo:", contador.frecuencia_elemento("rojo"))
print("Frecuencia de azul:", contador.frecuencia_elemento("azul"))
print("Frecuencia de amarillo:", contador.frecuencia_elemento("amarillo"))

#Ejercicio 12 - Selector de rango con tuplas
#Entender el problema
    #Entrada: Recibir dos o más rangos mediante tuplas
    #Proceso: Crear los números de cada rango
    #         Unir los números sin repetir
    #Salida: Mostrar los rangos y sus elementos sin duplicados
#Bosquejar a mano
    # rango 1 = (1, 5)
    # range(1, 5) -> [1, 2, 3, 4]
    # rango 2 = (4, 7)
    # range(4, 7) -> [4, 5, 6]
    # al unirlos se eliminan los repetidos
    # resultado = [1, 2, 3, 4, 5, 6]
#Descubrir el patrón
    # Usamos range(inicio, fin) para generar los números
    # El límite final no se incluye
    # Convertimos los rangos en elementos de un set
    # El set elimina automáticamente los duplicados
    # Finalmente convertimos el resultado en una lista
#Escribir el código
class SelectorRango:
    def crear_rango(self, inicio, fin):
        return tuple(range(inicio, fin))
    def elementos_en_multiples_rangos(self, *rangos):
        elementos = set()
        for rango in rangos:
            inicio, fin = rango
            for numero in self.crear_rango(inicio, fin):
                elementos.add(numero)
        return list(elementos)
selector = SelectorRango()
print("Rango:", selector.crear_rango(1, 6))
rangos = [
    (1, 5),
    (3, 8),
    (10, 13)
]
print("Elementos sin duplicados:", selector.elementos_en_multiples_rangos(*rangos))

#Ejercicio 13 - Combinador de listas
#Entender el problema
    #Entrada: Recibir dos o más listas
    #Proceso: Tomar un elemento de cada lista según su posición
    #         Colocar los elementos uno después del otro
    #Salida: Mostrar la lista intercalada
#Bosquejar a mano
    # lista1 = [1, 2, 3]
    # lista2 = ["a", "b", "c"]
    # posición 0 -> 1, "a"
    # posición 1 -> 2, "b"
    # posición 2 -> 3, "c"
    # resultado = [1, "a", 2, "b", 3, "c"]
#Descubrir el patrón
    # Recorremos las listas utilizando sus posiciones
    # Tomamos un elemento de la primera lista
    # Agregamos después el elemento de la segunda lista
    # Para varias listas reutilizamos el método intercalar
#Escribir el código
class CombinadorListas:
    def intercalar(self, lista1, lista2):
        resultado = []
        for i in range(len(lista2)):
            resultado.append(lista1[i])
            resultado.append(lista2[i])
        return resultado
    def intercalar_multiples(self, *listas):
        resultado = listas[0]
        for lista in listas[1:]:
            resultado = self.intercalar(resultado, lista)
        return resultado
combinador = CombinadorListas()
lista1 = [1, 3, 5]
lista2 = [2, 4, 6]
print("Intercalación de dos listas:", combinador.intercalar(lista1, lista2))
lista3 = [7, 8, 9]
print(combinador.intercalar_multiples(lista1, lista2, lista3))

#Ejercicio 14 - Mapeo de estudiantes a notas
#Entender el problema
    #Entrada: Recibir nombres de estudiantes y sus notas
    #Proceso: Guardar cada estudiante con su nota
    #         Buscar estudiantes que superen la nota mínima
    #         Buscar la nota más alta
    #Salida: Mostrar estudiantes aprobados y mejor estudiante
#Bosquejar a mano
    # Carlos = 8
    # Ana = 6
    # Pedro = 9
    # nota mínima = 7
    # Carlos -> aprobado
    # Ana -> no aprobado
    # Pedro -> aprobado
    # aprobados = [Carlos, Pedro]
    # mejor estudiante = Pedro
#Descubrir el patrón
    # Usamos un diccionario para relacionar estudiante y nota
    # Recorremos el diccionario para revisar las notas
    # Comparamos cada nota con la nota mínima
    # Guardamos los estudiantes aprobados
    # Comparamos las notas para encontrar la mayor
#Escribir el código
class RegistroNotas:
    def __init__(self):
        self.notas = {}
    def registrar(self, estudiante, nota):
        self.notas[estudiante] = nota
    def estudiantes_aprobados(self, nota_minima):
        aprobados = []
        for estudiante, nota in self.notas.items():
            if nota >= nota_minima:
                aprobados.append(estudiante)
        return aprobados
    def mejor_estudiante(self):
        mejor = None
        nota_mayor = 0
        for estudiante, nota in self.notas.items():
            if nota > nota_mayor:
                mejor = estudiante
                nota_mayor = nota
        return mejor, nota_mayor
registro = RegistroNotas()
registro.registrar("Carlos", 8.5)
registro.registrar("Ana", 9.2)
registro.registrar("Luis", 6.5)
registro.registrar("Maria", 7.8)
registro.registrar("Pedro", 5.9)
print("Registro de notas:", registro.notas)
print("Estudiantes aprobados:", registro.estudiantes_aprobados(7))
print("Mejor estudiante:", registro.mejor_estudiante())

#Ejercicio 15 - Divisores de un número
#Entender el problema
    #Entrada: Recibir un número
    #Proceso: Revisar qué números dividen exactamente al número
    #         Guardar los divisores encontrados
    #         Comprobar si la suma de los divisores propios es igual al número
    #Salida: Mostrar los divisores y si el número es perfecto
#Bosquejar a mano
    # numero = 6
    # 6 % 1 = 0 -> divisor
    # 6 % 2 = 0 -> divisor
    # 6 % 3 = 0 -> divisor
    # 6 % 4 != 0 -> no es divisor
    # 6 % 5 != 0 -> no es divisor
    # 6 % 6 = 0 -> divisor
    # divisores = [1, 2, 3, 6]
    # suma de divisores propios = 1 + 2 + 3 = 6
    # 6 = 6 -> es perfecto
#Descubrir el patrón
    # Recorremos desde 1 hasta el número
    # Usamos % para comprobar si la división es exacta
    # Guardamos los números que sean divisores
    # Para comprobar si es perfecto no contamos el mismo número
    # Sumamos los divisores propios y comparamos con el número
#Escribir el código
class DivisorFinder:
    def encontrar_divisores(self, numero):
        divisores = []
        for i in range(1, numero + 1):
            if numero % i == 0:
                divisores.append(i)
        return tuple(divisores)
    def es_perfecto(self, numero):
        divisores = self.encontrar_divisores(numero)
        suma = 0
        for divisor in divisores:
            if divisor != numero:
                suma += divisor
        if suma == numero:
            return True
        else:
            return False
    def encontrar_multiples_divisores(self, *numeros):
        resultado = {}
        for numero in numeros:
            divisores = self.encontrar_divisores(numero)
            resultado[numero] = divisores
        return resultado
finder = DivisorFinder()
print("Divisores de 12:", finder.encontrar_divisores(12))
print("¿6 es perfecto?:", finder.es_perfecto(6))
print("¿10 es perfecto?:", finder.es_perfecto(10))
numeros = [6, 10, 12, 15]
print("Divisores:", finder.encontrar_multiples_divisores(*numeros))

#Ejercicio 16 - Codificador/Decodificador
#Entender el problema
    #Entrada: Recibir una letra o palabra y un desplazamiento
    #Proceso: Buscar la posición de cada letra en el alfabeto
    #         Mover la posición según el desplazamiento
    #         Volver al inicio cuando se llegue al final
    #Salida: Mostrar la letra o palabra codificada
#Bosquejar a mano
    # texto = "hola"
    # desplazamiento = 3
    # h -> posición 7 -> k
    # o -> posición 14 -> r
    # l -> posición 11 -> o
    # a -> posición 0 -> d
    # resultado = "krod"
#Descubrir el patrón
    # Usamos una cadena con el alfabeto
    # Buscamos la posición de cada letra con index()
    # Sumamos el desplazamiento a la posición
    # Usamos % 26 para regresar al inicio del alfabeto
    # Obtenemos la nueva letra usando su posición
#Escribir el código
class CodificadorCesar:
    def __init__(self):
        self.historial = {}
    def codificar_letra(self, letra, desplazamiento):
        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        posicion = alfabeto.index(letra)
        nueva_posicion = (posicion + desplazamiento) % 26
        nueva_letra = alfabeto[nueva_posicion]
        return nueva_letra
    def codificar_palabra(self, palabra, desplazamiento):
        resultado = ""
        for letra in palabra:
            letra_codificada = self.codificar_letra(letra, desplazamiento)
            resultado += letra_codificada
        self.historial[palabra] = resultado
        return resultado
codificador = CodificadorCesar()
print("Letra codificada:", codificador.codificar_letra("a", 3))
print("Palabra codificada:", codificador.codificar_palabra("hola", 3))
print("Historial:", codificador.historial)

#Ejercicio 17 - Grupo de edades
#Entender el problema
    #Entrada: Recibir varias edades
    #Proceso: Clasificar cada edad según su rango
    #         Guardar las edades dentro de cada categoría
    #         Calcular el promedio de cada grupo
    #Salida: Mostrar los grupos y sus promedios
#Bosquejar a mano
    # Carlos = 10 -> niño
    # Ana = 16 -> adolescente
    # Pedro = 30 -> adulto
    # Luis = 70 -> mayor
    # Cada edad se guarda en su grupo correspondiente
#Descubrir el patrón
    # Usamos condiciones para determinar la categoría
    # Creamos un diccionario con una lista para cada grupo
    # Recorremos las edades y las agregamos a su categoría
    # Sumamos las edades de cada grupo
    # Dividimos la suma para la cantidad de edades
#Escribir el código
class AgrupadorEdades:
    def __init__(self):
        self.grupos = {}
    def clasificar_edad(self, edad):
        if edad <= 11:
            return "niño"
        elif edad <= 17:
            return "adolescente"
        elif edad <= 59:
            return "adulto"
        else:
            return "mayor"
    def agrupar_por_categoria(self, *edades):
        self.grupos = {
            "niño": [],
            "adolescente": [],
            "adulto": [],
            "mayor": []
        }
        for edad in edades:
            categoria = self.clasificar_edad(edad)
            self.grupos[categoria].append(edad)
        return self.grupos
    def edad_promedio_categoria(self, categoria):
        edades = self.grupos[categoria]
        if len(edades) == 0:
            return 0
        suma = 0
        for edad in edades:
            suma += edad
        promedio = suma / len(edades)
        return promedio
agrupador = AgrupadorEdades()
print("Clasificación de 10:", agrupador.clasificar_edad(10))
print("Clasificación de 15:", agrupador.clasificar_edad(15))
print("Clasificación de 30:", agrupador.clasificar_edad(30))
print("Clasificación de 65:", agrupador.clasificar_edad(65))
grupos = agrupador.agrupar_por_categoria(8, 10, 15, 17, 20, 35, 40, 65, 70)
print("Grupos:", grupos)
print("Promedio de niños:", agrupador.edad_promedio_categoria("niño"))
print("Promedio de adolescentes:", agrupador.edad_promedio_categoria("adolescente"))
print("Promedio de adultos:", agrupador.edad_promedio_categoria("adulto"))
print("Promedio de mayores:", agrupador.edad_promedio_categoria("mayor"))

#Ejercicio 18 - Matriz de distancias
#Entender el problema
    #Entrada: Recibir dos puntos con coordenadas
    #Proceso: Calcular la diferencia entre las coordenadas
    #         Elevar las diferencias al cuadrado
    #         Sumar los resultados
    #         Sacar la raíz cuadrada
    #Salida: Mostrar la distancia entre los puntos
#Bosquejar a mano
    # punto1 = (0, 0)
    # punto2 = (3, 4)
    # diferencia x = 3 - 0 = 3
    # diferencia y = 4 - 0 = 4
    # 3^2 = 9
    # 4^2 = 16
    # 9 + 16 = 25
    # raíz de 25 = 5
    # distancia = 5
#Descubrir el patrón
    # Usamos la fórmula de distancia euclidiana
    # Obtenemos las coordenadas de cada punto
    # Calculamos la diferencia de x y de y
    # Elevamos ambas diferencias al cuadrado
    # Sumamos y sacamos la raíz cuadrada
#Escribir el código
class CalculadorDistancia:
    def __init__(self):
        self.distancias = []
    def distancia_euclidiana(self, p1, p2):
        x1 = p1[0]
        y1 = p1[1]
        x2 = p2[0]
        y2 = p2[1]
        diferencia_x = x2 - x1
        diferencia_y = y2 - y1
        resultado = (diferencia_x ** 2) + (diferencia_y ** 2)
        distancia = resultado ** 0.5
        self.distancias.append(distancia)
        return distancia
    def punto_mas_cercano(self, referencia, *puntos):
        if not puntos:
            return None
        punto_cercano = None
        menor_distancia = float('inf')   
        for punto in puntos:
            dist = self.distancia_euclidiana(referencia, punto)
            if dist < menor_distancia:
                menor_distancia = dist
                punto_cercano = punto
        return punto_cercano
calculador = CalculadorDistancia()
p1 = (0, 0)
p2 = (3, 4)
distancia = calculador.distancia_euclidiana(p1, p2)
print(f"La distancia es: {distancia}")

#Ejercicio 19 - Inventario de productos
#Entender el problema
    #Entrada: Recibir productos y sus cantidades
    #Proceso: Guardar los productos en el inventario
    #         Aumentar o disminuir las cantidades
    #         Buscar productos que estén por debajo del stock mínimo
    #Salida: Mostrar el inventario actualizado y los productos con poco stock
#Bosquejar a mano
    # pan = 10
    # vender 3
    # pan = 10 - 3 = 7
    # stock mínimo = 5
    # 7 >= 5 -> no tiene poco stock
#Descubrir el patrón
    # Usamos un diccionario para relacionar producto y cantidad
    # Para agregar stock guardamos la cantidad
    # Para restar stock comprobamos que el producto exista
    # También comprobamos que haya suficiente cantidad
    # Recorremos el inventario para encontrar productos bajo el mínimo
#Escribir el código
class Inventario:
    def __init__(self):
        self.productos = {}
    def agregar_stock(self, producto, cantidad):
        self.productos[producto] = cantidad
    def restar_stock(self, producto, cantidad):
        if producto not in self.productos:
            return False
        if self.productos[producto] >= cantidad:
            self.productos[producto] -= cantidad
            return True
        else:
            return False
    def productos_bajo_stock(self, minimo):
        bajo_stock = []
        for producto, cantidad in self.productos.items():
            if cantidad < minimo:
                bajo_stock.append(producto)
        return bajo_stock
inventario = Inventario()
inventario.agregar_stock("Arroz", 20)
inventario.agregar_stock("Leche", 5)
inventario.agregar_stock("Pan", 8)
inventario.agregar_stock("Café", 15)
print("Inventario:", inventario.productos)
print("Restar arroz:", inventario.restar_stock("Arroz", 5))
print("Restar café:", inventario.restar_stock("Café", 20))
print("Inventario actualizado:", inventario.productos)
print("Productos bajo stock:", inventario.productos_bajo_stock(10))

#Ejercicio 20 - Analizador de patrones en textos
#Entender el problema
    #Entrada: Recibir un texto con varias palabras
    #Proceso: Separar el texto en palabras
    #         Buscar palabras que comiencen con un patrón
    #         Agrupar las palabras según su longitud
    #         Eliminar palabras repetidas
    #Salida: Mostrar las palabras encontradas, grupos y palabras únicas
#Bosquejar a mano
    # texto = "python programa programacion java python programa"
    # palabras = ["python", "programa", "programacion", "java", "python", "programa"]
    # patrón = "pro"
    # palabras que empiezan con "pro":
    # programa, programacion, programa
    # palabras repetidas -> python y programa
    # palabras únicas -> se eliminan las repeticiones
#Descubrir el patrón
    # Usamos split() para separar el texto en palabras
    # Usamos startswith() para buscar palabras que comiencen con un patrón
    # Usamos len() para conocer la longitud de cada palabra
    # Usamos un diccionario para agrupar las palabras por longitud
    # Usamos set() para eliminar palabras repetidas
#Escribir el código
class AnalizadorPatrones:
    def __init__(self):
        self.palabras = []
    def encontrar_palabras(self, texto, patron):
        encontradas = []
        self.palabras = texto.split()
        for palabra in self.palabras:
            if palabra.startswith(patron):
                encontradas.append(palabra)
        return encontradas
    def agrupar_por_longitud(self, texto):
        grupos = {}
        self.palabras = texto.split()
        for palabra in self.palabras:
            longitud = len(palabra)
            if longitud not in grupos:
                grupos[longitud] = []
            grupos[longitud].append(palabra)
        return grupos
    def palabras_unicas(self):
        unicas = set(self.palabras)
        return unicas
analizador = AnalizadorPatrones()
texto = "python programa programacion java python programa"
print("Palabras con patrón 'pro':", analizador.encontrar_palabras(texto, "pro"))
print("Agrupadas por longitud:", analizador.agrupar_por_longitud(texto))
print("Palabras únicas:", analizador.palabras_unicas())
