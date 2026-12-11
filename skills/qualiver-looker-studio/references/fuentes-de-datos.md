# Fuentes de datos

## Reglas Qualiver

- La única fuente de los tableros es **Google Sheets**.
- No se conecta Looker Studio directo a **AppSheet** ni a **Power Apps**. Si el cliente trabaja en esas plataformas, los datos se llevan a Google Sheets (la tabla de la app ya en Sheets, una copia, una exportación o una automatización) y el tablero se conecta a esa hoja.
- Toda información temporal se organiza con una **hoja de calendario**, incluyendo meses sin registros.
- Se priorizan estructuras ordenadas y consistentes.

## Identificar las hojas necesarias

Por cada informe, arma con el usuario esta tabla. Llénala solo con lo que ves en los archivos o lo que el usuario confirma:

| Archivo de Sheets | Hoja (pestaña) | Para qué sirve | Columna de fecha | Columnas clave (comercial, cliente, etc.) | Indicadores que salen de aquí |
|---|---|---|---|---|---|

Si no puedes abrir el archivo, pide al usuario los encabezados exactos (o una captura de la primera fila). No supongas nombres como "Fecha", "Vendedor" o "Valor" si no los has visto.

## Lista de revisión de la estructura

Revisa cada hoja antes de conectarla. Lo que no cumpla se reporta como pendiente; no se corrige en los datos del cliente sin preguntar.

- [ ] Una sola fila de encabezados, en la fila 1, sin celdas combinadas.
- [ ] Un registro por fila (sin subtotales ni filas vacías intermedias).
- [ ] Columnas de fecha con formato de fecha real (no texto).
- [ ] Números como números (sin símbolos de moneda escritos como texto).
- [ ] Los mismos nombres escritos igual (ej. el mismo comercial no aparece con dos escrituras).
- [ ] Las columnas que unen tablas (cliente, comercial, referencia…) existen en ambas hojas con los mismos valores.
- [ ] La hoja no tiene columnas que cambian de nombre o de posición con frecuencia.

## Hoja de calendario (Regla Qualiver)

Sirve para que los gráficos en el tiempo muestren todos los periodos, aunque en alguno no haya registros (un mes en cero debe verse como cero, no desaparecer).

1. Pregunta si el cliente ya tiene una hoja de calendario. Si existe, inspecciona sus columnas y úsala.
2. Si no existe, propón crearla en el mismo archivo de Sheets o en uno de apoyo. **Estructura sugerida** (confírmala con el usuario):

| Columna | Contenido |
|---|---|
| Fecha | Todos los días del periodo, uno por fila |
| Año | Año de la fecha |
| Mes | Número del mes (1–12) |
| NombreMes | Nombre del mes |
| AñoMes | Año y mes juntos (ej. 2026-03), para unir con metas mensuales |

   Fórmula sugerida para la columna Fecha (configuración regional en español; ajusta las fechas de inicio y fin con el usuario):

   ```
   =SECUENCIA(FECHA(2027;12;31)-FECHA(2024;1;1)+1;1;FECHA(2024;1;1))
   ```

   Si la hoja está en configuración en inglés, la función es `SEQUENCE` y el separador es la coma.

3. En Looker Studio, une el calendario con los datos usando **Combinar datos**:
   - Tabla izquierda: **calendario**.
   - Tabla derecha: los datos del cliente.
   - Tipo de unión: **externa izquierda** (left outer), por la fecha (o por AñoMes si es mensual).
   - Dimensión de periodo del gráfico: la fecha **del calendario**.
4. En el estilo del gráfico, configura los datos faltantes para que se muestren como **0** cuando aplique.

## Combinaciones (uniones entre tablas)

- Solo une tablas por columnas que el usuario confirme que corresponden. No inventes relaciones.
- Anota cada combinación: tablas, tipo de unión, columnas de unión y para qué gráfico se usa.
- Recuerda: un filtro solo afecta a una combinación si el campo del filtro está incluido en esa combinación. Tenlo en cuenta al diseñar los filtros (ver `filtros.md`).
