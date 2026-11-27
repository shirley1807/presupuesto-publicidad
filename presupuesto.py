campanas = [
    ("video en redes", 6, 30),
    ("email marketing", 5, 20),
    ("feria local", 5, 20),
]
presupuesto = 10

def mejor_inversion(campanas, presupuesto):
    # Parte A: Programación Dinámica - Mochila 0/1 Clase 15
    n = len(campanas)
    tabla = [[0] * (presupuesto + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        nombre, costo, retorno = campanas[i - 1]
        for w in range(presupuesto + 1):
            if costo <= w:
                tabla[i][w] = max(tabla[i - 1][w], tabla[i - 1][w - costo] + retorno)
            else:
                tabla[i][w] = tabla[i - 1][w]

    elegidas = []
    w = presupuesto
    for i in range(n, 0, -1):
        if tabla[i][w] != tabla[i - 1][w]:
            nombre, costo, retorno = campanas[i - 1]
            elegidas.append(nombre)
            w -= costo

    elegidas.reverse()
    return tabla[n][presupuesto], elegidas

def inversion_greedy(campanas, presupuesto):
    # Parte B: Greedy por densidad retorno/costo - Clase 13
    ordenadas = sorted(campanas, key=lambda c: c[2] / c[1], reverse=True)
    elegidas = []
    gasto = 0
    retorno_total = 0
    for nombre, costo, retorno in ordenadas:
        if gasto + costo <= presupuesto:
            elegidas.append(nombre)
            gasto += costo
            retorno_total += retorno
    return retorno_total, elegidas

if __name__ == "__main__":
    retorno_dp, elegidas_dp = mejor_inversion(campanas, presupuesto)
    retorno_greedy, elegidas_greedy = inversion_greedy(campanas, presupuesto)

    print(f"Presupuesto: ${presupuesto} mil")
    print("---")
    print(f"Programación Dinámica (óptima): Retorno = ${retorno_dp} mil")
    print(f"  Campañas elegidas: {elegidas_dp}")
    print("---")
    print(f"Greedy (por densidad): Retorno = ${retorno_greedy} mil")
    print(f"  Campañas elegidas: {elegidas_greedy}")
    print("---")
    print(f"El Greedy pierde ${retorno_dp - retorno_greedy} mil por elegir solo el video en redes.")
