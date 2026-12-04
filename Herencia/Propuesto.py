#Ejercicio 1 - Vehiculo
# 1) ENTENDER EL PROBLEMA

# Entrada - que me dan
# Los datos de un vehiculo y sus caracteristicas especificas.

# Proceso - que hago con eso
# Crear una clase base Vehiculo con marca y modelo.
# Crear clases hijas Auto y Moto con sus atributos propios.

# Salida - que debo mostrar
# La informacion de cada vehiculo segun su tipo.
# Ejemplo de entrada:
# Auto Toyota Corolla con 4 puertas.
# Salida esperada:
# Toyota Corolla — 4 puertas


# 2) BOSQUEJO A MANO

# MOLDE (clase base Vehiculo):
# marca, modelo

# CLASE HIJA (Auto):
# Hereda marca y modelo de Vehiculo.
# Agrega puertas.
# Metodo __str__().

# CLASE HIJA (Moto):
# Hereda marca y modelo de Vehiculo.
# Agrega cilindraje.
# Metodo __str__().


# 3) DESCUBRIR EL PATRON

# La clase Vehiculo contiene los atributos comunes.
# Auto y Moto heredan esos atributos y agregan los suyos.
# Cada clase hija tiene su propia version de __str__().
# Esto es polimorfismo: cada objeto muestra su informacion
# de manera diferente.


# 4) IMPLEMENTACION DEL CODIGO

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def __str__(self):
        return f"{self.marca} {self.modelo}"

class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def __str__(self):
        return f"{self.marca} {self.modelo} — {self.puertas} puertas"

class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindraje):
        super().__init__(marca, modelo)
        self.cilindraje = cilindraje

    def __str__(self):
        return f"{self.marca} {self.modelo} — {self.cilindraje}cc"

# --- Uso ---
auto = Auto("Toyota", "Corolla", 4)
moto = Moto("Honda", "CBR", 600)
for v in [auto, moto]:
    print(v)

#Ejercicio 2 - Animal
# 1) ENTENDER EL PROBLEMA

# Entrada - que me dan
# Los nombres de diferentes animales.

# Proceso - que hago con eso
# Crear una clase base Animal con el metodo hablar().
# Crear clases hijas que sobrescriban el metodo hablar()
# con el sonido propio de cada animal.

# Salida - que debo mostrar
# El nombre de cada animal junto con su sonido.
# Ejemplo de entrada:
# 3 animales: Rex, Felix y Piolin.
# Salida esperada:
# Rex: Guau, Felix: Miau, Piolin: Pio

# 2) BOSQUEJO A MANO

# MOLDE (clase base Animal):
# nombre
# Metodo hablar() que muestra "(sonido)".

# CLASE HIJA (Perro):
# Hereda nombre de Animal.
# Metodo hablar(): Guau.

# CLASE HIJA (Gato):
# Hereda nombre de Animal.
# Metodo hablar(): Miau.

# CLASE HIJA (Canario):
# Hereda nombre de Animal.
# Metodo hablar(): Pio.


# 3) DESCUBRIR EL PATRON

# La clase Animal tiene un metodo hablar() general.
# Cada clase hija sobrescribe ese metodo con su propio sonido.
# Esto es polimorfismo: un mismo metodo tiene diferentes
# comportamientos segun el objeto.


# 4) IMPLEMENTACION DEL CODIGO
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print(f"{self.nombre}: (sonido)")

class Perro(Animal):
    def hablar(self):
        print(f"{self.nombre}: ¡Guau!")

class Gato(Animal):
    def hablar(self):
        print(f"{self.nombre}: Miau")

class Ave(Animal):
    def hablar(self):
        print(f"{self.nombre}: Pío pío")

# Uso polimórfico
animales = [Perro("Rex"), Gato("Felix"), Ave("Piolín")]
for a in animales:
    a.hablar()

#Ejercicio 3 - Empleado
# 1) ENTENDER EL PROBLEMA
# Entrada - que me dan
# Los datos de empleados con diferentes formas de pago.

# Proceso - que hago con eso
# Crear una clase base abstracta Empleado con el metodo
# sueldo_mensual().
# Crear clases hijas que calculen el sueldo de manera diferente.

# Salida - que debo mostrar
# El sueldo mensual de cada empleado.
# Ejemplo de entrada:
# Empleado por horas: 160 horas trabajadas × 8.
# Empleado fijo: sueldo de 1500.
# Salida esperada:
# 1280.00, 1500.00


# 2) BOSQUEJO A MANO
# MOLDE (clase base Empleado):
# nombre
# Metodo abstracto sueldo_mensual().

# CLASE HIJA (EmpleadoPorHoras):
# Hereda nombre de Empleado.
# Agrega horas_trabajadas y tarifa.
# Metodo sueldo_mensual() = horas_trabajadas * tarifa.

# CLASE HIJA (EmpleadoFijo):
# Hereda nombre de Empleado.
# Agrega sueldo_fijo.
# Metodo sueldo_mensual() = sueldo_fijo.

# 3) DESCUBRIR EL PATRON
# La clase Empleado define un metodo abstracto que obliga
# a las clases hijas a implementar su propio calculo.
# Cada empleado calcula su sueldo de manera diferente.


# 4) IMPLEMENTACION DEL CODIGO

class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def sueldo_mensual(self):
        raise NotImplementedError

    def __str__(self):
        return f"{self.nombre}: ${self.sueldo_mensual():.2f}"


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, horas, tarifa):
        super().__init__(nombre)
        self.horas = horas
        self.tarifa = tarifa

    def sueldo_mensual(self):
        return self.horas * self.tarifa


class EmpleadoFijo(Empleado):
    def __init__(self, nombre, sueldo):
        super().__init__(nombre)
        self.sueldo = sueldo

    def sueldo_mensual(self):
        return self.sueldo


# Nómina polimórfica
empleados = [
    EmpleadoPorHoras("Ana", 160, 8),
    EmpleadoFijo("Luis", 1500)
]

nomina = 0
for e in empleados:
    print(e)
    nomina += e.sueldo_mensual()

print(f"Total nómina: ${nomina:.2f}")