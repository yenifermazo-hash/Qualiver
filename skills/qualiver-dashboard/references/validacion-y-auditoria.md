# Validación y auditoría

## Parte 1 – Validar un tablero propio antes de entregar

Los resultados deben corresponder a los datos originales en Google Sheets.

1. Elige al menos 3 cifras de control: un total anual, un mes concreto y un valor del detalle filtrado (por comercial o cliente).
2. Calcula esas mismas cifras directamente en Google Sheets (suma/filtro sobre las columnas reales).
3. Compara con lo que muestra el tablero. Anota el resultado:

| Cifra | Filtros aplicados | Tablero | Google Sheets | ¿Cuadra? |
|---|---|---|---|---|

4. Si no cuadra, revisa en este orden: rango de fechas del componente, filtros que lo afectan, tipo de agregación (suma, conteo, promedio), duplicados por combinaciones, fechas guardadas como texto, filas excluidas por filtros del gráfico.
5. No entregues como validado algo que no comparaste.

## Parte 2 – Auditar un tablero existente

Revisa cada punto y clasifica cada hallazgo:

- **Error confirmado** – lo comprobaste.
- **Posible problema** – hay indicios; di qué falta para confirmarlo.
- **Recomendación** – mejora según el estándar Qualiver. Lo que no sea del estándar va como **Sugerencia (requiere aprobación)**.

### Lista de revisión

**Organización**
- [ ] Páginas organizadas por secciones y con nombres claros.
- [ ] El tipo de tablero (gerencial, diario, producción) corresponde a su público y uso.
- [ ] Tableros diarios y de producción en una sola página/pantalla.

**Distribución de indicadores (gerencial)**
- [ ] Orden: mensual → anual (2–3 tarjetas + barras) → últimos 30 días → filtros → detalle.
- [ ] Indicadores principales visibles sin buscar.

**Fuentes de datos**
- [ ] Solo Google Sheets; sin conexión directa a AppSheet o Power Apps.
- [ ] Existe hoja de calendario y los gráficos en el tiempo la usan (aparecen meses sin registros).
- [ ] Combinaciones con uniones correctas (sin duplicar valores).

**Filtros**
- [ ] Existen los filtros principales: fechas, comercial, cliente.
- [ ] El filtro de fechas no altera mensual, anual ni últimos 30 días.
- [ ] Comercial y cliente afectan indicadores generales y detalle.
- [ ] Ningún gráfico queda fuera de un filtro que debería afectarlo (revisar combinaciones).

**Periodos**
- [ ] Cada indicador tiene el periodo que dice su título.
- [ ] No hay mezclas de periodos dentro de una misma comparación.

**Metas**
- [ ] Las metas vienen de una fuente del cliente (no inventadas ni escritas a mano en el gráfico sin respaldo).
- [ ] El nivel de la meta coincide con lo que se compara (mes con mes, comercial con comercial).
- [ ] El cálculo de cumplimiento es el acordado.

**Presentación**
- [ ] Colores corporativos y logo del cliente.
- [ ] Uniformidad entre páginas (encabezado, filtros, tarjetas).
- [ ] Títulos, formatos de número, moneda y porcentaje correctos.

**Pantallas**
- [ ] Tamaño del lienzo acorde al dispositivo principal.
- [ ] Legible en el dispositivo real (sobre todo TV y celular).

**Publicación**
- [ ] Permisos de editor y lector correctos.
- [ ] Acceso por enlace con el nivel acordado.
- [ ] Envíos programados funcionando, si aplica.

### Formato del informe de auditoría

```
AUDITORÍA – [Cliente] – [Tablero]
Fuente de la revisión: (acceso directo / capturas / descripción)

ERRORES CONFIRMADOS
1. [Qué] – [Dónde] – [Cómo se comprobó] – [Corrección propuesta]

POSIBLES PROBLEMAS
1. [Qué] – [Dónde] – [Qué falta para confirmarlo]

RECOMENDACIONES (estándar Qualiver)
1. ...

SUGERENCIAS (fuera del estándar, requieren aprobación)
1. ...
```
