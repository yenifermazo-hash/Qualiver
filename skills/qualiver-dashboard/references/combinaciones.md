# Combinaciones de datos

Antes de unir, completa para cada tabla una frase que describa cada fila. Compara claves, tipos, espacios, mayúsculas, zona horaria, nulos y duplicados. Define qué filas conservar. Evita unir hechos de distinta granularidad directamente.

Ejemplo ficticio. Dos ventas de 40 y 60 para un vendedor y mes, y una meta mensual de 120. Si unes la meta a cada venta y la sumas obtienes 240. Agrega ventas por vendedor y mes, garantiza una fila de meta por la misma clave y une ambos resultados. El cumplimiento es 100 / 120 = 83,33 %. Para varios vendedores divide las sumas en lugar de promediar porcentajes.

En Data Studio prepara las claves con el mismo tipo en cada fuente. Usa el primer día del mes y el ID del vendedor. En la combinación incluye solo esas dimensiones y las métricas agregadas. Si necesitas meses sin ventas, usa una base completa de mes y vendedor como tabla izquierda y uniones izquierdas. Un calendario mensual por sí solo no aporta vendedores. Si la meta no está definida por cliente, no la multipliques al filtrar clientes. Acuerda el alcance del indicador.

Revisa filas sin correspondencia, totales antes y después, claves únicas y filtros. Distingue cero ventas de meta desconocida. Si el denominador es cero o falta, muestra sin dato. Prueba también fechas límite y filtros simultáneos.
