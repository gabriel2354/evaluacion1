import random
from time import perf_counter

# - Algoritmos --
def linear_search(a, x):
    for i, v in enumerate(a):
        if v == x:
            return i
    return -1

def binary_search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        elif a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# - Medición --
def medir_promedio(busqueda, arr, consultas):
    total = 0.0
    for q in consultas:
        t0 = perf_counter()
        _ = busqueda(arr, q)
        total += perf_counter() - t0
    return total / len(consultas)

if __name__ == "__main__":
    # 20.000 enteros ordenados 
    n = 20_000
    arr = list(range(n))

    # 10 consultas: 5 presentes + 5 ausentes 
    presentes = random.sample(arr, 5)
    ausentes = [n + random.randint(1, 10_000) for _ in range(5)]
    consultas = presentes + ausentes
    random.shuffle(consultas)

    prom_lineal = medir_promedio(linear_search, arr, consultas)
    prom_binaria = medir_promedio(binary_search, arr, consultas)

    print("Consultas:", consultas)
    print(f"Promedio búsqueda LINEAL : {prom_lineal*1e6:,.2f} µs")
    print(f"Promedio búsqueda BINARIA: {prom_binaria*1e6:,.2f} µs")
    if prom_binaria > 0:
        print(f"La lineal fue ~{prom_lineal/prom_binaria:.1f}× más lenta (aprox.).")
