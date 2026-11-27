# Informe de Decisión - Presupuesto de Publicidad

## 1. Greedy (Clase 13)
El Greedy por densidad falla porque elige el video en redes primero, ya que tiene la mejor densidad (30/6 = 5.0), y obtiene solo 30. Se queda con 4 de presupuesto que ya no alcanza para ninguna otra campaña. La propiedad que no se cumple es la de elección voraz: tomar lo mejor localmente no garantiza lo mejor globalmente, porque en la mochila 0/1 no se puede partir una campaña para aprovechar el espacio que sobra.

## 2. Divide y Vencerás (Clase 14)
Este problema no se resuelve con Divide y Vencerás porque sus subproblemas no son independientes. Al decidir si incluir o no una campaña, el presupuesto que queda cambia y afecta a todas las decisiones siguientes. No se puede partir el problema en mitades independientes y luego combinarlas, como se haría con MergeSort, porque la condición del paradigma que se rompe es la independencia entre subproblemas.

## 3. Programación Dinámica (Clase 15)
En mi tabla el estado es `tabla[i][w]`, que significa el mejor retorno usando las primeras `i` campañas con un presupuesto `w`. Los subproblemas se superponen porque la misma combinación de campañas y presupuesto se vuelve a evaluar muchas veces. En cada casilla se evalúa la decisión de incluir o no la campaña `i`: si no se incluye vale `tabla[i-1][w]`, si se incluye vale `tabla[i-1][w-costo] + retorno`, y se queda con el máximo de los dos.

## 4. Backtracking (Clase 16)
Con 3 campañas el Backtracking exploraría todos los subconjuntos posibles, es decir `2^3 = 8` subconjuntos, lo cual es totalmente viable. Con 30 campañas exploraría `2^30 = 1.073.741.824` subconjuntos, más de mil millones. Dejaría de ser viable porque su crecimiento es exponencial: cada campaña que se agrega duplica el trabajo, y con 30 ya es imposible de resolver en un tiempo razonable.
