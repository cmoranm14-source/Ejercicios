#EJERCICIO #1-JERARQUIA PERSONA ->PASAJERO/EMPLEADO
#Modela una empresa aérea con Persona como clase base y Pasajero y Empleado como hijas. Cada hija añade su propio atributo y método.

# 1) ENTENDER EL PROBLEMA

# Entrada - que me dan
# los datos de una persona mas los especificos

# Proceso - que hago con eso
# clase base con lo comun, hijas con lo especifico

# Salida - que debo mostrar
# presentacion adaptada a cada tipo
# Ejemplo de entrada:
# Pasajero Ana con reserva AB1
# Salida esperada:
# Pasajero Ana [reserva: AB1] · 500 millas


# 2) BOSQUEJO A MANO

# MOLDE (clase base Persona):
# nombre, cedula

# CLASE HIJA (Pasajero):
# Hereda nombre y cedula de Persona.
# Agrega codigo_reserva.
# Metodo sumar_millas().

# CLASE HIJA (Empleado):
# Hereda nombre y cedula de Persona.
# Agrega codigo_emp y salario.
# Metodo aumentar_salario().


# 3) DESCUBRIR EL PATRON

# Este es el ejemplo canonico. Veras la misma estructura
# en el proyecto de aerolinea del final.

# Fijate que __str__ se sobrescribe en cada hija:
# mismo nombre, comportamiento distinto.
# Eso es polimorfismo.


# 4) ESCRIBIR EL CODIGO
class Persona:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def presentarse(self):
        print(f"Soy {self.nombre}, cédula {self.cedula}")

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Pasajero(Persona):
    def __init__(self, nombre, cedula, codigo_reserva):
        super().__init__(nombre, cedula)         # inicializa lo del padre
        self.codigo_reserva = codigo_reserva
        self.millas = 0

    def sumar_millas(self, m):
        self.millas += m

    def __str__(self):
        return f"Pasajero {self.nombre} [reserva: {self.codigo_reserva}] · {self.millas} millas"


class Empleado(Persona):
    def __init__(self, nombre, cedula, codigo_emp, salario):
        super().__init__(nombre, cedula)
        self.codigo_emp = codigo_emp
        self.salario = salario

    def aumentar_salario(self, porcentaje):
        self.salario *= (1 + porcentaje / 100)

    def __str__(self):
        return f"Empleado {self.nombre} [{self.codigo_emp}] · ${self.salario:.2f}"


p = Pasajero("Ana", "0912345678", "AB-1234")
e = Empleado("Luis", "0987654321", "EMP-01", 1200)

p.sumar_millas(500)
e.aumentar_salario(10)


p.presentarse()
e.presentarse()

#EJERCICIO #2)
#POLIMORFISMO CON FIGURAS GEOMÉTRICAS
#Clase base Figura con método area(). Clases hijas Rectangulo, Circulo, Triangulo que la implementan.

# 1) ENTENDER EL PROBLEMA

# Entrada - que me dan
# figuras de distinta forma

# Proceso - que hago con eso
# una lista mixta de figuras

# Salida - que debo mostrar
# las areas de todas, con un mismo bucle
# Ejemplo de entrada:
# 3 figuras distintas
# Salida esperada:
# Areas: 15, 78.54, 6


# 2) BOSQUEJO A MANO

# figuras = [Rectangulo(5,3), Circulo(5), Triangulo(4,3)]

# for f in figuras:
#     print(f.area())

# Resultado:
# 15, 78.54, 6
# Cada figura calcula su area de manera diferente.


# 3) DESCUBRIR EL PATRON

# El polimorfismo permite utilizar un mismo metodo
# en diferentes clases, aunque cada una lo ejecute
# de manera distinta.
#
# Todas las figuras tienen el metodo area(),
# pero cada figura utiliza su propia formula.


# 4) IMPLEMENTACION DEL CODIGO

import math

class Figura:
    def area(self):
        raise NotImplementedError("Cada figura debe implementar area()")

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area(self):
        return self.base * self.altura

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def area(self):
        return math.pi * self.radio ** 2

class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area(self):
        return (self.base * self.altura) / 2

figuras = [
    Rectangulo(5, 3),
    Circulo(5),
    Triangulo(4, 3)
]

for f in figuras:
    print(f"{type(f).__name__}: {f.area():.2f}")

total = sum(f.area() for f in figuras)
print(f"Área total: {total:.2f}")