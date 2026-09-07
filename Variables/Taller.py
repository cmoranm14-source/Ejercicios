#Ejercicio 1 - Calcular IVA 15% y precio final
#Entender el problema 
    #Entrada: Leer precio
    #Proceso: Multiplicar el precio por 0.10 para descuento
    #         Multiplicar el precio por 0.15 para el iva
    #         Sumar el precio con el iva y restar el descuento
    #Salida:   Mostrar el descuento, iva y el precio final 
#Bosquejar a mano 
    #precio = 100
    #Paso 1: 100 * 0.10 = 10
    #Paso 2: 100 * 0.15 = 15
    #Paso 3: 100 + 15 - 10 = 105
    #Salida: Descuento: 10
    #        Iva:15
    #        Precio Final: 105
#Descubrir el patron 
    #Como vamos a usar una cantidad fija ponemos IVA y DESCUENTO en mayuscula 
    #El precio que pueden ingresar puede ser decimal float
    #Usamos operaciones matematicas para calcular el precio, iva y descuento
#Escribir el codigo 
#IVA = 0.15
#ESCUENTO = 0.10
#precio = float(input("Ingrese el precio: "))
#descuento = precio * DESCUENTO
#iva = precio * IVA
#total = precio + iva - descuento
#print(f"Descuento: ${descuento:.2f}")
#print(f"Iva: ${iva:.2f}")
#print(f"Precio Final: ${total:.2f}")

# Ejercicio 2 - Par o Impar y múltiplos

# Entender el problema
    # Entrada: Leer el numero
    # Proceso: Usar las condicionales
    #         Si el numero es divisible entre dos y el residuo es 0 es par
    #         Sino el numero es impar
    #         Si es divisible entre 3 y 5 es múltiplo de ambos
    #         Si es divisible entre 3 es múltiplo de 3
    #         Si es divisible entre 5 es múltiplo de 5
    # Salida: Mostrar si es par o impar y sus múltiplos

# Bosquejar a mano
    # numero = 15
    # 15 / 2 sobra 1 es impar
    # 15 / 3 sobra 0 es múltiplo de 3
    # 15 / 5 sobra 0 es múltiplo de 5
    # Salida: El numero es impar
    #         Es múltiplo de 3 y de 5

# Descubrir el patron
    # Usamos % para obtener el residuo
    # numero % 2 == 0 -> es par
    # numero % 3 == 0 -> es múltiplo de 3
    # numero % 5 == 0 -> es múltiplo de 5

# Escribir el codigo
#numero = int(input("Ingrese el numero: "))
#resultado = "Par" if numero % 2 == 0 else "Impar"
#print(f"{numero} es {resultado}")
#if numero % 3 == 0 and numero % 5 == 0:
#    print(f"{numero} es múltiplo de 3 y de 5")
#elif numero % 3 == 0:
#    print(f"{numero} es múltiplo de 3")
#elif numero % 5 == 0:
#    print(f"{numero} es múltiplo de 5")
#else:
#    print(f"{numero} no es múltiplo de 3 ni de 5")

# Ejercicio 3 - Convertir hora a segundos

# Entender el problema
    # Entrada: Leer una hora en formato hh:mm:ss
    # Proceso: Separar las horas, minutos y segundos usando split(":")
    #         Convertir cada parte a entero
    #         Multiplicar las horas por 3600
    #         Multiplicar los minutos por 60
    #         Sumar los segundos
    # Salida: Mostrar los segundos totales

# Bosquejar a mano
    # hora = 02:30:15
    # 2 horas = 2 * 3600 = 7200 segundos
    # 30 minutos = 30 * 60 = 1800 segundos
    # 15 segundos = 15 segundos
    # Total = 7200 + 1800 + 15 = 9015 segundos
    # Salida: 9015 segundos

# Descubrir el patron
    # Usamos split(":") para separar la hora
    # "02:30:15" -> ["02", "30", "15"]
    # Convertimos cada parte a entero
    # segundos totales = horas * 3600 + minutos * 60 + segundos

# Escribir el codigo
#hora = input("Ingrese la hora (hh:mm:ss): ")
#partes = hora.split(":")
#horas = int(partes[0])
#minutos = int(partes[1])
#segundos = int(partes[2])
#total = horas * 3600 + minutos * 60 + segundos
#print(f"Segundos totales: {total}")

# Ejercicio 4 - Descomponer un monto en monedas

# Entender el problema
    # Entrada: Leer el monto en dólares
    # Proceso: Convertir el monto a centavos
    #          Calcular cuántas monedas de $0.25, $0.10, $0.05 y $0.01 se necesitan
    # Salida: Mostrar la cantidad de cada moneda

# Bosquejar a mano
    # monto = $0.87
    # 87 centavos
    # 25 × 3 = 75 centavos    quedan 12 centavos
    # 10 × 1 = 10 centavos    quedan 2 centavos
    # 5 × 0 = 0
    # 1 × 2 = 2 centavos
    # Salida:
    # $0.25 × 3
    # $0.10 × 1
    # $0.05 × 0
    # $0.01 × 2

# Descubrir el patron
    # Convertimos los dólares a centavos multiplicando por 100
    # Usamos // para obtener la cantidad de monedas
    # Usamos % para obtener el resto

# Escribir el codigo
monto = float(input("Monto: $"))

centavos = int(round(monto * 100))
resto = centavos

m25 = resto // 25; resto = resto % 25
m10 = resto // 10; resto = resto % 10
m05 = resto // 5;  resto = resto % 5
m01 = resto // 1;  resto = resto % 1

print(f"$0.25 × {m25}")
print(f"$0.10 × {m10}")
print(f"$0.05 × {m05}")
print(f"$0.01 × {m01}")