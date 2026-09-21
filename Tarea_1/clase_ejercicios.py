#Ejercicio 1 - Registro de edades
#Entender el problema
    #Entrada: Recibir varias edades
    #Proceso: Validar que cada edad esté entre 1 y 120
    #         Guardar las edades válidas y calcular su promedio
    #Salida: Mostrar el promedio de las edades válidas
#Bosquejar a mano
    # edades = [20, 25, 30, 40]
    # 20, 25, 30 y 40 -> edades válidas
    # suma = 20 + 25 + 30 + 40 = 115
    # promedio = 115 / 4 = 28.75
#Descubrir el patrón
    # Recorremos cada edad recibida
    # Si la edad está entre 1 y 120, la guardamos
    # Sumamos las edades válidas
    # Dividimos la suma entre la cantidad de edades
    # Retornamos el promedio
class RegistroEdades:
    def __init__(self):
        self.edades = []
    def validar_edad(self, edad):
        return 1 <= edad <= 120
    def cargar_edades(self, *args):
        for edad in args:
            if self.validar_edad(edad):
                self.edades.append(edad)
        return self.edades
    def promedio(self):
        suma = 0
        if len(self.edades) == 0:
            return 0
        for edad in self.edades:
            suma += edad
        promedio = suma / len(self.edades)
        return promedio
registro = RegistroEdades()
edad = [20, 25, 30, 40]
registro.cargar_edades(*edad)
print(f"Promedio: {registro.promedio()}")

#Ejercicio 2 - Inventario de productos
#Entender el problema
    #Entrada: Recibir varios productos con nombre y precio
    #Proceso: Guardar los productos y seleccionar los que tengan precio mayor que 0
    #Salida: Mostrar los productos con precio válido
#Bosquejar a mano
    # productos = [("Laptop", 800), ("Mouse", 25), ("Teclado", 0),
    #              ("Monitor", 300), ("Cable", -5)]
    # Laptop -> válido
    # Mouse -> válido
    # Teclado -> no válido
    # Monitor -> válido
    # Cable -> no válido
    # productos válidos = [("Laptop", 800), ("Mouse", 25), ("Monitor", 300)]
#Descubrir el patrón
    # Guardamos cada producto como una tupla
    # Recorremos todos los productos
    # Revisamos el precio de cada producto
    # Si el precio es mayor que 0, lo agregamos a la lista
    # Usamos *args para agregar varios productos
class Inventario:
    def __init__(self):
        self.productos = []
    def agregar_producto(self, nombre, precio):
        self.productos.append((nombre, precio))
    def productos_validos(self):
        productos_mayor = []
        for producto in self.productos:
            if producto[1] > 0:
                productos_mayor.append(producto)
        return productos_mayor
    def agregar_multiples(self, *args):
        for nombre, precio in args:
            self.agregar_producto(nombre, precio)
inventario = Inventario()
inventario.agregar_multiples(
("Laptop", 800),
("Mouse", 25),
("Teclado", 0),
("Monitor", 300),
("Cable", -5))
print(inventario.productos_validos())

#Ejercicio 3 - Catálogo de productos
#Entender el problema
    #Entrada: Recibir productos con nombre y precio
    #Proceso: Guardar productos, calcular el total y buscar productos por rango
    #Salida: Mostrar los productos, el total y los productos del rango
#Bosquejar a mano
    # productos = {"Celular": 500, "Mouse": 25, "Laptop": 900}
    # total = 500 + 25 + 900 = 1425
    # rango = 20 a 100
    # Mouse = 25 -> está dentro del rango
    # resultado = [("Mouse", 25)]
#Descubrir el patrón
    # Guardamos los productos en un diccionario
    # El nombre es la clave y el precio es el valor
    # Recorremos los precios para calcular el total
    # Comparamos cada precio con el rango indicado
    # Guardamos los productos que estén dentro del rango
class Catalogo:
    def __init__(self):
        self.productos = {}
    def agregar_producto(self, nombre, precio):
        self.productos[nombre] = precio
    def calcular_total(self):
        suma = 0
        for producto in self.productos.values():
            suma += producto
        return suma
    def productos_por_rango(self, precio_min, precio_max):
        lista_producto = []
        for producto in self.productos.items():
            precio_producto = producto[1]
            if precio_min <= precio_producto <= precio_max:
                lista_producto.append(producto)
        return lista_producto
catalogo = Catalogo()
catalogo.agregar_producto("Celular", 500)
catalogo.agregar_producto("Mouse", 25)
catalogo.agregar_producto("Laptop", 900)
print("Productos:", catalogo.productos)
print(f"Total: {catalogo.calcular_total()}")
print(catalogo.productos_por_rango(20, 100))

#Ejercicio 4 - Analizador de temperaturas
#Entender el problema
    #Entrada: Recibir varias temperaturas
    #Proceso: Guardarlas, calcular el promedio y buscar temperaturas altas
    #Salida: Mostrar el promedio y las temperaturas mayores al límite
#Bosquejar a mano
    # temperaturas = [18, 25, 30, 15, 28, 22]
    # suma = 18 + 25 + 30 + 15 + 28 + 22 = 138
    # promedio = 138 / 6 = 23
    # límite = 24
    # temperaturas altas = [25, 30, 28]
#Descubrir el patrón
    # Guardamos las temperaturas en una lista
    # Recorremos la lista para sumar las temperaturas
    # Dividimos la suma entre la cantidad
    # Comparamos cada temperatura con el límite
    # Guardamos las temperaturas que sean mayores
class AnalizadorTemperaturas:
    def __init__(self):
        self.temperaturas = []
    def agregar_temperatura(self, temperatura):
        self.temperaturas.append(temperatura)
    def calcular_promedio(self):
        suma = 0
        for temp in self.temperaturas:
            suma += temp
        promedio = suma / len(self.temperaturas)
        return promedio
    def temperaturas_altas(self, limite):
        temp_mayores = []
        for temperatura in self.temperaturas:
            if temperatura > limite:
                temp_mayores.append(temperatura)
        return temp_mayores
    def agregar_multiples(self, *temperaturas):
        for temperatura in temperaturas:
            self.temperaturas.append(temperatura)
analizartemp = AnalizadorTemperaturas()
valor = [18, 25, 30, 15, 28, 22]
analizartemp.agregar_multiples(*valor)
print(analizartemp.calcular_promedio())
print(analizartemp.temperaturas_altas(24))

#Ejercicio 5 - Gestor de tareas
#Entender el problema
    #Entrada: Recibir tareas y su estado de completada
    #Proceso: Guardar las tareas, buscar las pendientes y contar las completadas
    #Salida: Mostrar las tareas pendientes y la cantidad de completadas
#Bosquejar a mano
    # tareas = [("Estudiar Python", True), ("Hacer ejercicio", False),
    #           ("Leer el capítulo 3", True), ("Resolver ejercicios", False),
    #           ("Preparar exposición", False)]
    # pendientes = ["Hacer ejercicio", "Resolver ejercicios", "Preparar exposición"]
    # completadas = 2
#Descubrir el patrón
    # Guardamos cada tarea como una tupla
    # La posición 0 contiene el nombre
    # La posición 1 contiene True o False
    # Si es False, agregamos la tarea a pendientes
    # Si es True, aumentamos el contador de completadas
class GestorTareas:
    def __init__(self):
        self.lista_tarea = []
    def agregar_tarea(self, nombre, completada):
        self.lista_tarea.append((nombre, completada))
    def tareas_pendientes(self):
        self.incompleta = []
        for tarea in self.lista_tarea:
            if not tarea[1]:
                self.incompleta.append(tarea[0])
        return self.incompleta
    def contar_completadas(self):
        contador = 0
        for tarea in self.lista_tarea:
            if tarea[1]:
                contador += 1
        return contador
    def agregar_multiples(self, *tareas):
        for nombre, completada in tareas:
            self.agregar_tarea(nombre, completada)
gestortarea = GestorTareas()
gestortarea.agregar_multiples(
("Estudiar Python", True),
("Hacer ejercicio", False),
("Leer el capítulo 3", True),
("Resolver ejercicios", False),
("Preparar exposición", False)
)
print(gestortarea.tareas_pendientes())
print(gestortarea.contar_completadas())

#Ejercicio 6 - Gestor de palabras
#Entender el problema
    #Entrada: Recibir varias palabras
    #Proceso: Guardarlas, buscar palabras largas y verificar si existe una palabra
    #Salida: Mostrar las palabras largas y el resultado de la búsqueda
#Bosquejar a mano
    # palabras = ["sol", "python", "casa", "programacion", "codigo", "IA"]
    # longitud mínima = 5
    # palabras largas = ["python", "programacion", "codigo"]
    # buscar "python" -> existe -> True
#Descubrir el patrón
    # Guardamos las palabras en una lista
    # Recorremos cada palabra y revisamos su longitud
    # Si cumple el mínimo, la agregamos
    # Comparamos cada palabra para buscar la indicada
    # Retornamos True si existe y False si no existe
class GestorPalabras:
    def __init__(self):
        self.lista = []
    def registrar_palabra(self, palabra):
        self.lista.append(palabra)
    def palabras_largas(self, longitud):
        palabra_mayor = []
        for palabra in self.lista:
            if len(palabra) >= longitud:
                palabra_mayor.append(palabra)
        return palabra_mayor
    def buscar_palabra(self, palabra):
        for pal in self.lista:
            if pal == palabra:
                return True
        return False
    def registrar_multiples(self, *palabras):
        for palabra in palabras:
            self.registrar_palabra(palabra)
gestor = GestorPalabras()
datos = ["sol", "python", "casa", "programacion", "codigo", "IA"]
gestor.registrar_multiples(*datos)
print("Palabras largas:", gestor.palabras_largas(5))
print("¿Existe python?:", gestor.buscar_palabra("python"))

#Ejercicio 7 - Gestor de productos
#Entender el problema
    #Entrada: Recibir productos con nombre y precio
    #Proceso: Guardarlos, buscar productos baratos y encontrar el precio más alto
    #Salida: Mostrar los productos baratos y el precio mayor
#Bosquejar a mano
    # Arroz = 2.50
    # Leche = 1.20
    # Pan = 0.80
    # Cafe = 4.00
    # Huevos = 3.50
    # precio máximo = 2.50
    # baratos = ["Arroz", "Leche", "Pan"]
    # precio más alto = 4.00
#Descubrir el patrón
    # Guardamos los productos en un diccionario
    # Recorremos los productos para comparar sus precios
    # Guardamos los nombres cuyo precio sea menor o igual al máximo
    # Comparamos los precios para encontrar el mayor
class GestorProductos:
    def __init__(self):
        self.productos = {}
    def agregar_producto(self, nombre, precio):
        self.productos[nombre] = precio
    def productos_baratos(self, precio_maximo):
        menor_precio = []
        for precio in self.productos.items():
            if precio[1] <= precio_maximo:
                menor_precio.append(precio[0])
        return menor_precio
    def precio_mas_alto(self):
        precio_alto = 0
        for precio in self.productos.items():
            if precio[1] > precio_alto:
                precio_alto = precio[1]
        return precio_alto
    def agregar_multiples(self, *productos):
        for nombre, precio in productos:
            self.agregar_producto(nombre, precio)
gestor1 = GestorProductos()
gestor1.agregar_producto("Arroz", 2.50)
gestor1.agregar_producto("Leche", 1.20)
gestor1.agregar_producto("Pan", 0.80)
gestor1.agregar_producto("Cafe", 4.00)
gestor1.agregar_producto("Huevos", 3.50)
print("Productos:", gestor1.productos)
print("Productos baratos:", gestor1.productos_baratos(2.50))
print("Precio más alto:", gestor1.precio_mas_alto())

#Ejercicio 8 - Gestor de ventas
#Entender el problema
    #Entrada: Recibir vendedores y montos de venta
    #Proceso: Registrar las ventas, buscar vendedores destacados y calcular el total
    #Salida: Mostrar los vendedores destacados y el total de ventas
#Bosquejar a mano
    # ventas = [("Carlos", 150), ("Ana", 200), ("Luis", 100)]
    # mínimo = 150
    # Carlos = 150 -> destacado
    # Ana = 200 -> destacada
    # Luis = 100 -> no destacado
    # total = 150 + 200 + 100 = 450
#Descubrir el patrón
    # Guardamos cada vendedor con su monto en un diccionario
    # Recorremos las ventas y comparamos con el monto mínimo
    # Guardamos los vendedores que cumplan la condición
    # Sumamos todos los montos para obtener el total
class GestorVentas:
    def __init__(self):
        self.vendido = {}
    def registrar_venta(self, vendedor, monto):
        self.vendido[vendedor] = monto
    def agregar_ventas(self, *ventas):
        for vendedor, monto in ventas:
            self.registrar_venta(vendedor, monto)
    def vendedores_destacados(self, monto_minimo):
        destacados = []
        for vendedor, monto in self.vendido.items():
            if monto >= monto_minimo:
                destacados.append(vendedor)
        return destacados
    def total_ventas(self):
        suma = 0
        for monto in self.vendido.values():
            suma += monto
        return suma
gestos2 = GestorVentas()
ventas = [("Carlos", 150), ("Ana", 200), ("Luis", 100)]
gestos2.agregar_ventas(*ventas)
print(gestos2.vendedores_destacados(150))
print(gestos2.total_ventas())

#Ejercicio 9 - Gestor de estudiantes
#Entender el problema
    #Entrada: Recibir estudiantes con sus notas
    #Proceso: Registrar notas, determinar estados, buscar aprobados y calcular promedio
    #Salida: Mostrar los estados, aprobados y promedio
#Bosquejar a mano
    # Carlos = 8.5 -> aprobado
    # Ana = 9.2 -> aprobado
    # Luis = 6.5 -> reprobado
    # Maria = 7.0 -> aprobado
    # Pedro = 5.8 -> reprobado
    # aprobados = ["Carlos", "Ana", "Maria"]
    # promedio = 7.4
#Descubrir el patrón
    # Guardamos cada estudiante con su nota
    # Si la nota es mayor o igual a 7, está aprobado
    # Recorremos los estudiantes para obtener los aprobados
    # Sumamos las notas y dividimos entre la cantidad de estudiantes
class GestorEstudiantes:
    def __init__(self):
        self.registro_Estudiante = {}
    def registrar_estudiante(self, nombre, nota):
        self.registro_Estudiante[nombre] = nota
    def estado_estudiante(self, nombre):
        if nombre in self.registro_Estudiante:
            nota = self.registro_Estudiante[nombre]
            if nota >= 7:
                return "Aprobado"
            else:
                return "Reprobado"
        else:
            return "No registrado"
    def estudiantes_aprobados(self):
        lista_aprobado = []
        for nombre, nota in self.registro_Estudiante.items():
            if nota >= 7:
                lista_aprobado.append(nombre)
        return lista_aprobado
    def promedio_notas(self):
        suma = 0
        for nota in self.registro_Estudiante.values():
            suma += nota
        promedio = suma / len(self.registro_Estudiante)
        return promedio
    def registrar_multiples(self, *estudiantes):
        for nombre, nota in estudiantes:
            self.registrar_estudiante(nombre, nota)
gestor3 = GestorEstudiantes()
estudiantes = [
("Carlos", 8.5),
("Ana", 9.2),
("Luis", 6.5),
("Maria", 7.0),
("Pedro", 5.8)
]
gestor3.registrar_multiples(*estudiantes)
gestor3.registrar_multiples(*estudiantes)
print("Estudiantes:", gestor3.registro_Estudiante)
print("Estado de Carlos:", gestor3.estado_estudiante("Carlos"))
print("Estudiantes aprobados:", gestor3.estudiantes_aprobados())
print("Promedio:", gestor3.promedio_notas())

#Ejercicio 10 - Inventario de stock
#Entender el problema
    #Entrada: Recibir productos y cantidades
    #Proceso: Guardar el stock, aumentar cantidades, buscar bajo stock y calcular el total
    #Salida: Mostrar el inventario, productos bajo stock y total
#Bosquejar a mano
    # Arroz = 10
    # Leche = 5 + 4 = 9
    # Pan = 2
    # Cafe = 8
    # Huevos = 3
    # límite = 3
    # bajo stock = ["Pan", "Huevos"]
    # total = 10 + 9 + 2 + 8 + 3 = 32
#Descubrir el patrón
    # Guardamos los productos en un diccionario
    # La cantidad se almacena como valor
    # Para agregar stock sumamos la nueva cantidad
    # Comparamos las cantidades con el límite
    # Sumamos todas las cantidades para obtener el total
class Inventario:
    def __init__(self):
        self.productos = {}
    def agregar_producto(self, nombre, cantidad):
        self.productos[nombre] = cantidad
    def agregar_stock(self, nombre, cantidad):
        self.productos[nombre] += cantidad
    def productos_bajo_stock(self, limite):
        bajo_stock = []
        for nombre, cantidad in self.productos.items():
            if cantidad <= limite:
                bajo_stock.append(nombre)
        return bajo_stock
    def total_productos(self):
        total = 0
        for cantidad in self.productos.values():
            total += cantidad
        return total
    def agregar_multiples(self, *productos):
        for nombre, cantidad in productos:
            self.agregar_producto(nombre, cantidad)
inventario = Inventario()
productos = [
("Arroz", 10),
("Leche", 5),
("Pan", 2),
("Cafe", 8),
("Huevos", 3)
]
inventario.agregar_multiples(*productos)
inventario.agregar_stock("Leche", 4)
print("Inventario:", inventario.productos)
print("Productos bajo stock:", inventario.productos_bajo_stock(3))
print("Total de productos:", inventario.total_productos())

#Ejercicio 11 - Validador de contraseñas
#Entender el problema
    #Entrada: Recibir una o varias contraseñas
    #Proceso: Revisar longitud, números y letras mayúsculas
    #Salida: Mostrar si cada contraseña es segura o insegura
#Bosquejar a mano
    # Hola1234 -> longitud correcta + número + mayúscula -> segura
    # python -> longitud incorrecta + sin número + sin mayúscula -> insegura
    # Mundo2026 -> longitud correcta + número + mayúscula -> segura
    # abc -> longitud incorrecta + sin número + sin mayúscula -> insegura
#Descubrir el patrón
    # Primero verificamos que tenga mínimo 8 caracteres
    # Recorremos la contraseña para buscar un número
    # Recorremos la contraseña para buscar una mayúscula
    # Si cumple las tres condiciones, es segura
    # Repetimos el proceso para todas las contraseñas
class ValidadorPassword:
    def validar_longitud(self, password):
        if len(password) >= 8:
            return True
        else:
            return False
    def contiene_numero(self, password):
        for caracter in password:
            if caracter.isdigit():
                return True
        return False
    def contiene_mayuscula(self, password):
        for caracter in password:
            if caracter.isupper():
                return True
        return False
    def password_segura(self, password):
        if self.validar_longitud(password) and self.contiene_numero(password) and self.contiene_mayuscula(password):
            return "Contraseña segura"
        else:
            return "Contraseña insegura"
    def evaluar_passwords(self, *passwords):
        resultados = []
        for password in passwords:
            resultado = self.password_segura(password)
            resultados.append((password, resultado))
        return resultados
validador = ValidadorPassword()
passwords = [
"Hola1234",
"python",
"Mundo2026",
"abc"
]
print("Resultado de Hola1234:", validador.password_segura("Hola1234"))
print("Resultado de python:", validador.password_segura("python"))
print("Resultado de Mundo2026:", validador.password_segura("Mundo2026"))
print("Evaluación de todas:", validador.evaluar_passwords(*passwords))

#Ejercicio 12 - Analizador de palabras
#Entender el problema
    #Entrada: Recibir uno o varios textos
    #Proceso: Contar palabras, encontrar la más larga y contar una letra
    #Salida: Mostrar los resultados del análisis
#Bosquejar a mano
    # texto = "Python es un lenguaje poderoso"
    # palabras = ["Python", "es", "un", "lenguaje", "poderoso"]
    # cantidad = 5
    # palabra más larga = "poderoso"
    # letra "o" = 2
#Descubrir el patrón
    # Usamos split() para separar el texto en palabras
    # Recorremos las palabras para encontrar la más larga
    # Recorremos los caracteres para contar una letra
    # Para varios textos repetimos el análisis
    # Guardamos cada resultado en una lista
class AnalizadorPalabras:
    def _init_(self):
        self.texto = ""
    def agregar_texto(self, texto):
        self.texto = texto
    def contar_palabras(self):
        palabras = self.texto.split()
        return len(palabras)
    def palabra_mas_larga(self):
        palabras = self.texto.split()
        palabra_larga = ""
        for palabra in palabras:
            if len(palabra) > len(palabra_larga):
                palabra_larga = palabra
        return palabra_larga
    def contar_letra(self, letra):
        contador = 0
        for caracter in self.texto.lower():
            if caracter == letra.lower():
                contador += 1
        return contador
    def analizar_textos(self, *textos):
        resultados = []
        for texto in textos:
            self.agregar_texto(texto)
            cantidad = self.contar_palabras()
            palabra_larga = self.palabra_mas_larga()
            resultados.append((cantidad, palabra_larga))
        return resultados
analizador = AnalizadorPalabras()
analizador.agregar_texto("Python es un lenguaje poderoso")
print("Cantidad de palabras:", analizador.contar_palabras())
print("Palabra más larga:", analizador.palabra_mas_larga())
print("Cantidad de letras o:", analizador.contar_letra("o"))
textos = [
"Hola mundo",
"Aprender Python es divertido",
"Programar requiere practica"
]
print("Análisis de textos:", analizador.analizar_textos(*textos))

#Ejercicio 13 - Gestor de reservas
#Entender el problema
    #Entrada: Recibir nombres y cantidad de personas
    #Proceso: Registrar, cancelar y buscar reservas grandes
    #Salida: Mostrar reservas, cantidad de personas y resumen
#Bosquejar a mano
    # Carlos = 2
    # Ana = 5
    # Luis = 3
    # Maria = 6
    # total = 16 personas
    # reservas grandes >= 4 = ["Ana", "Maria"]
    # cancelar Luis -> quedan 3 reservas
#Descubrir el patrón
    # Guardamos las reservas en un diccionario
    # El nombre es la clave y las personas son el valor
    # Para cancelar verificamos que exista y usamos del
    # Sumamos las personas para obtener el total
    # Comparamos con el mínimo para encontrar reservas grandes
class GestorReservas:
    def __init__(self):
        self.reservas = {}
    def reservar(self, nombre, personas):
        self.reservas[nombre] = personas
    def cancelar(self, nombre):
        if nombre in self.reservas:
            del self.reservas[nombre]
    def cantidad_personas(self):
        total = 0
        for personas in self.reservas.values():
            total += personas
        return total
    def reservas_grandes(self, minimo):
        grandes = []
        for nombre, personas in self.reservas.items():
            if personas >= minimo:
                grandes.append(nombre)
        return grandes
    def resumen(self):
        resultado = {
            "reservas": len(self.reservas),
            "personas": self.cantidad_personas(),
            "grandes": len(self.reservas_grandes(4))
        }
        return resultado
gestor = GestorReservas()
gestor.reservar("Carlos", 2)
gestor.reservar("Ana", 5)
gestor.reservar("Luis", 3)
gestor.reservar("Maria", 6)
print("Reservas:", gestor.reservas)
print("Total de personas:", gestor.cantidad_personas())
print("Reservas grandes:", gestor.reservas_grandes(4))
print("Resumen:", gestor.resumen())
gestor.cancelar("Luis")
print("Después de cancelar:", gestor.reservas)

#Ejercicio 14 - Conversor de temperaturas
#Entender el problema
    #Entrada: Recibir temperaturas en Celsius o Fahrenheit
    #Proceso: Convertir temperaturas y comprobar si son bajas
    #Salida: Mostrar las temperaturas convertidas y el resultado
#Bosquejar a mano
    # 25 °C -> 77 °F
    # 77 °F -> 25 °C
    # 5 °C -> menor que 10 -> temperatura baja
    # 0, 10, 20, 30 y 40 °C -> convertir a Fahrenheit
#Descubrir el patrón
    # Aplicamos la fórmula de Celsius a Fahrenheit
    # Aplicamos la fórmula de Fahrenheit a Celsius
    # Comparamos Celsius con 10 para saber si es baja
    # Recorremos varias temperaturas
    # Guardamos cada conversión en una lista
class ConversorTemperatura:
    def celsius_a_fahrenheit(self, celsius):
        fahrenheit = celsius * 9 / 5 + 32
        return fahrenheit
    def fahrenheit_a_celsius(self, fahrenheit):
        celsius = (fahrenheit - 32) * 5 / 9
        return celsius
    def es_temperatura_baja(self, celsius):
        if celsius < 10:
            return True
        else:
            return False
    def convertir_temperaturas(self, *temperaturas):
        resultados = []
        for temperatura in temperaturas:
            resultado = self.celsius_a_fahrenheit(temperatura)
            resultados.append(resultado)
        return resultados
conversor = ConversorTemperatura()
print("25 °C a Fahrenheit:", conversor.celsius_a_fahrenheit(25))
print("77 °F a Celsius:", conversor.fahrenheit_a_celsius(77))
print("¿5 °C es baja?:", conversor.es_temperatura_baja(5))
temperaturas = [0, 10, 20, 30, 40]
print("Temperaturas:", conversor.convertir_temperaturas(*temperaturas))

#Ejercicio 15 - Cajero automático
#Entender el problema
    #Entrada: Recibir depósitos y retiros
    #Proceso: Actualizar el saldo y verificar si se puede retirar dinero
    #Salida: Mostrar el saldo después de las operaciones
#Bosquejar a mano
    # saldo inicial = 0
    # depósito 500 -> saldo = 500
    # retiro 200 -> saldo = 300
    # depósito 300 -> saldo = 600
    # retiro 100 -> saldo = 500
    # retiro 1000 -> no se puede
    # depósito 50 -> saldo = 550
#Descubrir el patrón
    # El saldo comienza en cero
    # Al depositar sumamos la cantidad
    # Antes de retirar verificamos si hay suficiente saldo
    # Si hay suficiente, restamos la cantidad
    # Recorremos las operaciones según su tipo
class CajeroAutomatico:
    def __init__(self):
        self.saldo = 0
    def depositar(self, cantidad):
        self.saldo += cantidad
    def retirar(self, cantidad):
        if self.puede_retirar(cantidad):
            self.saldo -= cantidad
            return True
        else:
            return False
    def consultar_saldo(self):
        return self.saldo
    def puede_retirar(self, cantidad):
        if cantidad <= self.saldo:
            return True
        else:
            return False
    def realizar_operaciones(self, *operaciones):
        for operacion in operaciones:
            if operacion[0] == "deposito":
                self.depositar(operacion[1])
            elif operacion[0] == "retiro":
                self.retirar(operacion[1])
        return self.saldo
cajero = CajeroAutomatico()
print("Saldo inicial:", cajero.consultar_saldo())
cajero.depositar(500)
print("Después del depósito:", cajero.consultar_saldo())
print("¿Puede retirar 200?:", cajero.puede_retirar(200))
print("Retiro:", cajero.retirar(200))
print("Saldo actual:", cajero.consultar_saldo())
operaciones = [
("deposito", 300),
("retiro", 100),
("retiro", 1000),
("deposito", 50)
]
print("Saldo final:", cajero.realizar_operaciones(*operaciones))

#Ejercicio 16 - Control de acceso
#Entender el problema
    #Entrada: Recibir movimientos de entrada y salida
    #Proceso: Registrar personas, eliminar personas y consultar quién está dentro
    #Salida: Mostrar la cantidad de personas dentro
#Bosquejar a mano
    # inicio = []
    # entra Carlos -> ["Carlos"]
    # entra Ana -> ["Carlos", "Ana"]
    # sale Carlos -> ["Ana"]
    # entra Pedro -> ["Ana", "Pedro"]
    # entra María -> ["Ana", "Pedro", "María"]
    # sale Pedro -> ["Ana", "María"]
    # entra Luis -> ["Ana", "María", "Luis"]
    # cantidad final = 3
#Descubrir el patrón
    # Guardamos las personas dentro en una lista
    # No agregamos una persona si ya está registrada
    # Para salir verificamos que la persona exista
    # Si existe, la eliminamos de la lista
    # Recorremos los movimientos y realizamos cada operación
class ControlAcceso:
    def __init__(self):
        self.personas = []
    def registrar_entrada(self, nombre):
        if nombre not in self.personas:
            self.personas.append(nombre)
    def registrar_salida(self, nombre):
        if nombre in self.personas:
            self.personas.remove(nombre)
            return True
        else:
            return False
    def esta_dentro(self, nombre):
        return nombre in self.personas
    def cantidad_personas(self):
        return len(self.personas)
    def registrar_movimientos(self, *movimientos):
        for movimiento in movimientos:
            if movimiento[0] == "entrada":
                self.registrar_entrada(movimiento[1])
            elif movimiento[0] == "salida":
                self.registrar_salida(movimiento[1])
        return self.cantidad_personas()
control = ControlAcceso()
print("Personas iniciales:", control.cantidad_personas())
control.registrar_entrada("Carlos")
control.registrar_entrada("Ana")
print("¿Carlos está dentro?:", control.esta_dentro("Carlos"))
print("Cantidad actual:", control.cantidad_personas())
print("Salida de Carlos:", control.registrar_salida("Carlos"))
print("¿Carlos está dentro?:", control.esta_dentro("Carlos"))
movimientos = [
("entrada", "Pedro"),
("entrada", "María"),
("entrada", "Ana"),
("salida", "Pedro"),
("entrada", "Luis")
]
print("Cantidad final:", control.registrar_movimientos(*movimientos))

#Ejercicio 17 - Gestor de asientos
#Entender el problema
    #Entrada: Recibir la cantidad de asientos y operaciones
    #Proceso: Reservar, liberar y consultar los asientos disponibles
    #Salida: Mostrar asientos disponibles y cantidad de reservados
#Bosquejar a mano
    # 5 asientos -> todos están libres
    # reservar 2 -> asiento 2 reservado
    # reservar 4 -> asiento 4 reservado
    # disponibles = [1, 3, 5]
    # reservados = 2
    # liberar 2 -> asiento 2 vuelve a estar libre
#Descubrir el patrón
    # Creamos una lista de asientos libres
    # El asiento 1 corresponde al índice 0
    # Usamos numero - 1 para acceder al asiento
    # Cambiamos Libre por Reservado al reservar
    # Cambiamos Reservado por Libre al liberar
    # Recorremos los asientos para buscar los disponibles
class GestorAsientos:
    def __init__(self, cantidad):
        self.asientos = ["Libre"] * cantidad
    def reservar_asiento(self, numero):
        if numero < 1 or numero > len(self.asientos):
            return False
        if self.asientos[numero - 1] == "Libre":
            self.asientos[numero - 1] = "Reservado"
            return True
        else:
            return False
    def liberar_asiento(self, numero):
        if numero < 1 or numero > len(self.asientos):
            return False
        if self.asientos[numero - 1] == "Reservado":
            self.asientos[numero - 1] = "Libre"
            return True
        else:
            return False
    def asientos_disponibles(self):
        disponibles = []
        for i in range(len(self.asientos)):
            if self.asientos[i] == "Libre":
                disponibles.append(i + 1)
        return disponibles
    def cantidad_reservados(self):
        contador = 0
        for asiento in self.asientos:
            if asiento == "Reservado":
                contador += 1
        return contador
    def procesar_reservas(self, *operaciones):
        for operacion in operaciones:
            if operacion[0] == "reservar":
                self.reservar_asiento(operacion[1])
            elif operacion[0] == "liberar":
                self.liberar_asiento(operacion[1])
        return self.cantidad_reservados()
sala = GestorAsientos(5)
print("Asientos iniciales:", sala.asientos)
print("Reservar asiento 2:", sala.reservar_asiento(2))
print("Reservar asiento 4:", sala.reservar_asiento(4))
print("Asientos disponibles:", sala.asientos_disponibles())
print("Cantidad reservados:", sala.cantidad_reservados())
print("Reservar asiento 2 nuevamente:", sala.reservar_asiento(2))
print("Liberar asiento 2:", sala.liberar_asiento(2))
operaciones = [
("reservar", 1),
("reservar", 3),
("reservar", 5),
("liberar", 4),
("reservar", 2)
]
print("Reservados:", sala.procesar_reservas(*operaciones))
print("Asientos disponibles :", sala.asientos_disponibles())

#Ejercicio 18 - Gestor de biblioteca
#Entender el problema
    #Entrada: Recibir libros con título, autor y disponibilidad
    #Proceso: Registrar libros, prestar libros y buscar libros disponibles
    #Salida: Mostrar los libros disponibles
#Bosquejar a mano
    # 1984 -> disponible
    # El principito -> disponible
    # Don Quijote -> no disponible
    # disponibles = ["1984", "El principito"]
    # prestar 1984 -> deja de estar disponible
    # disponibles = ["El principito"]
#Descubrir el patrón
    # Guardamos cada libro en un diccionario
    # Cada libro contiene autor y disponibilidad
    # Verificamos que el libro exista antes de prestarlo
    # Si está disponible, cambiamos su estado a False
    # Recorremos los libros para encontrar los disponibles
class GestorBiblioteca:
    def __init__(self):
        self.libros = {}
    def agregar_libro(self, titulo, autor, disponible):
        self.libros[titulo] = {
            "autor": autor,
            "disponible": disponible
        }
    def prestar_libro(self, titulo):
        if titulo not in self.libros:
            return False
        if self.libros[titulo]["disponible"]:
            self.libros[titulo]["disponible"] = False
            return True
        else:
            return False
    def libros_disponibles(self):
        disponibles = []
        for titulo, datos in self.libros.items():
            if datos["disponible"]:
                disponibles.append(titulo)
        return disponibles
    def agregar_multiples(self, *libros):
        for libro in libros:
            titulo, autor, disponible = libro
            self.agregar_libro(titulo, autor, disponible)
biblioteca = GestorBiblioteca()
biblioteca.agregar_multiples(
("1984", "George Orwell", True),
("El principito", "Antoine de Saint-Exupéry", True),
("Don Quijote", "Miguel de Cervantes", False)
)
print("Libros disponibles:", biblioteca.libros_disponibles())
print("Prestar 1984:", biblioteca.prestar_libro("1984"))
print("Libros disponibles:", biblioteca.libros_disponibles())

#Ejercicio 19 - Gestor de cursos
#Entender el problema
    #Entrada: Recibir cursos con cantidad de cupos
    #Proceso: Registrar cursos, inscribir estudiantes y reducir los cupos
    #Salida: Mostrar los cursos sin cupo
#Bosquejar a mano
    # Python = 3 cupos
    # Java = 2 cupos
    # Base de Datos = 1 cupo
    # Redes = 0 cupos
    # 3 inscripciones en Python -> queda en 0
    # cursos sin cupo = ["Python", "Redes"]
#Descubrir el patrón
    # Guardamos los cursos y sus cupos en un diccionario
    # Verificamos que el curso exista
    # Si tiene cupos disponibles, restamos uno
    # Si llega a cero, queda sin cupo
    # Recorremos los cursos para encontrar los que tengan cero
class GestorCursos:
    def __init__(self):
        self.cursos = {}
    def registrar_curso(self, nombre, cupos):
        self.cursos[nombre] = cupos
    def inscribir_estudiante(self, nombre_curso):
        if nombre_curso not in self.cursos:
            return False
        if self.cursos[nombre_curso] > 0:
            self.cursos[nombre_curso] -= 1
            return True
        else:
            return False
    def cursos_sin_cupo(self):
        sin_cupo = []
        for nombre, cupos in self.cursos.items():
            if cupos == 0:
                sin_cupo.append(nombre)
        return sin_cupo
    def registrar_multiples(self, *cursos):
        for curso in cursos:
            nombre, cupos = curso
            self.registrar_curso(nombre, cupos)
gestor = GestorCursos()
gestor.registrar_multiples(
("Python", 3),
("Java", 2),
("Base de Datos", 1),
("Redes", 0)
)
print("Cursos:", gestor.cursos)
print("Inscripción Python:", gestor.inscribir_estudiante("Python"))
print("Inscripción Python:", gestor.inscribir_estudiante("Python"))
print("Inscripción Python:", gestor.inscribir_estudiante("Python"))
print("Inscripción Python:", gestor.inscribir_estudiante("Python"))
print("Cursos sin cupo:", gestor.cursos_sin_cupo())

#Ejercicio 20 - Control de gastos
#Entender el problema
    #Entrada: Recibir gastos con descripción y monto
    #Proceso: Guardar los gastos, calcular el total y buscar gastos mayores a un límite
    #Salida: Mostrar los gastos y el total
#Bosquejar a mano
    # Comida = 15
    # Transporte = 8
    # Internet = 25
    # Cine = 12
    # Compras = 40
    # total = 15 + 8 + 25 + 12 + 40 = 100
    # mayores a 20 = ["Internet", "Compras"]
#Descubrir el patrón
    # Guardamos cada gasto como una tupla
    # La posición 0 contiene la descripción
    # La posición 1 contiene el monto
    # Recorremos los gastos para sumar los montos
    # Comparamos cada monto con el límite
    # Guardamos las descripciones que superen el límite
class ControlGastos:
    def __init__(self):
        self.gastos = []
    def registrar_gasto(self, descripcion, monto):
        self.gastos.append((descripcion, monto))
    def total_gastos(self):
        total = 0
        for gasto in self.gastos:
            total += gasto[1]
        return total
    def gastos_mayores(self, monto_minimo):
        mayores = []
        for gasto in self.gastos:
            if gasto[1] > monto_minimo:
                mayores.append(gasto[0])
        return mayores
    def registrar_multiples(self, *gastos):
        for gasto in gastos:
            descripcion, monto = gasto
            self.registrar_gasto(descripcion, monto)
control = ControlGastos()
control.registrar_multiples(
("Comida", 15),
("Transporte", 8),
("Internet", 25),
("Cine", 12),
("Compras", 40)
)
print("Gastos:", control.gastos)
print("Total de gastos:", control.total_gastos())
print("Gastos mayores a 20:", control.gastos_mayores(20))