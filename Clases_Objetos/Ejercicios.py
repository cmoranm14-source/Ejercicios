#Ejercicio 1 - Clase Rectangulo
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def __str__(self):
        return f"Rectángulo {self.base}×{self.altura}, área={self.area()}, perímetro={self.perimetro()}"

r = Rectangulo(5, 3)
print(r)
print(r.area())

#Ejercicio 2 - Clase Circulo

import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def circunferencia(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return f"Círculo r={self.radio}, área={self.area():.2f}"

c = Circulo(5)
print(c)                         

#Ejercicio 3 - Clase Estudiante

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []          # lista vacía inicial

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)

    def aprobado(self):
        return self.promedio() >= 7

    def __str__(self):
        return f"{self.nombre}: {self.notas} → prom={self.promedio():.2f}"

# --- Uso ---
ana = Estudiante("Ana")
for n in [8, 6, 9]:
    ana.agregar_nota(n)
print(ana)
print(f"Aprobado: {ana.aprobado()}")

#Ejercicio 4 - Clase Vehiculo

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.km = 0
        self._ultimo_mantenimiento = 0

    def recorrer(self, distancia):
        self.km += distancia

    def necesita_mantenimiento(self):
        return (self.km - self._ultimo_mantenimiento) >= 10000

    def hacer_mantenimiento(self):
        self._ultimo_mantenimiento = self.km
        print(f"Mantenimiento hecho a los {self.km} km")

    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.km} km"

auto = Vehiculo("Toyota", "Corolla")
auto.recorrer(15000)
print(auto)                                       # Toyota Corolla - 15000 km
print(f"Necesita mantenimiento: {auto.necesita_mantenimiento()}")
auto.hacer_mantenimiento()                        # se resetea el contador
print(f"Necesita mantenimiento: {auto.necesita_mantenimiento()}")