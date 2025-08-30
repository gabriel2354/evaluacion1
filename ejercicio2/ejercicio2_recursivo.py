# Ejercicio 2 - Algoritmos Recursivos en Python

# --- Función recursiva ---
def suma_lista_recursiva(lista):
    if not lista:  # Caso base
        return 0
    return lista[0] + suma_lista_recursiva(lista[1:])

# --- Función iterativa ---
def suma_lista_iterativa(lista):
    suma = 0
    for num in lista:
        suma += num
    return suma

# --- Pruebas ---
numeros = [1, 2, 3, 4, 5]

print("Lista:", numeros)
print("Suma recursiva:", suma_lista_recursiva(numeros))
print("Suma iterativa:", suma_lista_iterativa(numeros))
