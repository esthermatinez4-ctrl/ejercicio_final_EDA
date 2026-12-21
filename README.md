# ejercicio_final_EDA
# ahora o nunca. 

*Menos dudas, mejores compras.*

## ¿En qué consiste?

 La idea surge de las veces que hemos querido comprarnos varias cosas en rebajas pero no teníamos presupuesto para todo. Es una aplicación en Python que ayuda a elegir qué prendas comprar en función del presupuesto disponible y de las preferencias del usuario.
 Cada persona puede seleccionar las prendas que le interesan, valorarlas del 1 al 10 y obtener una recomendación de compra personalizada.

## Algoritmos utilizados

El proyecto es una adaptación del problema de la mochila 0/1, donde
el peso de cada objeto corresponde al precio de la prenda, su valor
a la preferencia y la capacidad de la mochila al presupuesto.

Para resolverlo he utilizado dos algoritmos:

- **Greedy:** selecciona las prendas según su relación entre preferencia
  y precio. Es rápido, aunque no siempre encuentra la mejor combinación.

- **Backtracking con poda:** explora las posibles combinaciones y descarta
  aquellas que superan el presupuesto, garantizando una solución óptima.

La aplicación permite comparar ambos resultados teniendo en cuenta
el dinero gastado, el ahorro, la satisfacción obtenida y el tiempo
de ejecución.

## Estructura del proyecto

| Archivo | Función |
|---------|---------|
| main.py | Inicio de la aplicación |
| productos.py | Catálogo de prendas |
| algoritmos.py | Implementación de los algoritmos |
| interfaz.py | Interfaz gráfica con Tkinter |
| pruebas.py | Comparación de tiempos de ejecución |
