campanas = [
    ("video en redes", 6, 30),
    ("email marketing", 5, 20),
    ("feria local", 5, 20),
]
presupuesto = 10

def inversion_greedy(campanas, presupuesto):
    # Greedy por densidad retorno/costo - Clase 13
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
    retorno_greedy, elegidas_greedy = inversion_greedy(campanas, presupuesto)
    print(f"Presupuesto: ${presupuesto} mil")
    print(f"Greedy (por densidad): Retorno = ${retorno_greedy} mil")
    print(f"  Campañas elegidas: {elegidas_greedy}")
