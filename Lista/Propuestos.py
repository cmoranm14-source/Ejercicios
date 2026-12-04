#Ejercicio 1 - Contar aparicion
lista = [1, 3, 2, 3, 4, 3, 5]
v = 3

count = 0
for x in lista:
    if x == v:
        count += 1
print(f"{v} aparece {count} veces")

print(f"{v} aparece {lista.count(v)} veces")

#Ejercicio 2 - Invertir lista
def InvertirLista():
    lista = [1, 2, 3, 4, 5]

    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    print(invertida)

    print(lista[::-1])

    print(list(reversed(lista)))

#Ejercicio 3 - Numeros unicos 
def NumerosUnicos():
    nums = [1, 3, 2, 3, 4, 1, 5, 2]

    # Manual (mantiene orden)
    unicos = []
    for x in nums:
        if x not in unicos:
            unicos.append(x)
    print(unicos)                       # [1, 3, 2, 4, 5]

    # Rápido (NO mantiene orden)
    print(list(set(nums)))

    # Rápido MANTENIENDO orden (Python 3.7+)
    print(list(dict.fromkeys(nums)))    # [1, 3, 2, 4, 5]   

#Ejercicio 4 - Segundo Mayor 
def SegundoMayor():
    nums = [5, 2, 9, 7, 9, 3, 8]

    mayor = float("-inf")
    segundo = float("-inf")

    for n in nums:
        if n > mayor:
            segundo = mayor     
            mayor = n
        elif n > segundo and n < mayor:
            segundo = n

    print(f"Mayor: {mayor}")
    print(f"Segundo: {segundo}")

#Ejercicio 5 - Fusionar dos listas 

def ListasOrdenadas():
    a = [1, 3, 5, 7]
    b = [2, 4, 6, 8, 10]

    resultado = []
    i = j = 0

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1

    resultado.extend(a[i:])
    resultado.extend(b[j:])

    print(resultado) 