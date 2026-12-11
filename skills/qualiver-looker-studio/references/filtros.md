# Configuración de filtros

Los filtros son el punto donde más errores aparecen. Diséñalos antes de construir y valídalos en modo de visualización.

## Filtros principales (Regla Qualiver)

1. **Calendario o rango de fechas.**
2. **Comercial o vendedor.**
3. **Cliente.**

Se pueden agregar filtros según el cliente (máquinas, referencias, canales, categorías…), siempre con columnas que existan en los datos.

## Reglas de comportamiento (Regla Qualiver)

- El filtro de fechas respeta los periodos definidos para cada indicador.
- Los filtros de comercial y cliente afectan los indicadores generales y los gráficos de detalle.
- Los indicadores mensuales y anuales **no** se modifican con el filtro de fechas del detalle.
- Ningún filtro debe alterar incorrectamente la información ni la estructura del tablero.

## Matriz de filtros

Antes de construir, llena y confirma esta matriz con el usuario:

| Componente | Periodo propio | ¿Lo afecta el filtro de fechas? | ¿Comercial? | ¿Cliente? | ¿Otros filtros? |
|---|---|---|---|---|---|
| Seguimiento mensual | Ej. año actual por mes | No | Sí | Sí | |
| Tarjetas anuales | Ej. año actual | No | Sí | Sí | |
| Seguimiento diario | Últimos 30 días | No | Sí | Sí | |
| Detalle (tablas y gráficos) | El que elija el usuario | Sí | Sí | Sí | |

(Los periodos de ejemplo se confirman con el cliente.)

## Cómo lograrlo en Looker Studio

### Periodo propio de cada indicador

En cada gráfico o tarjeta de seguimiento mensual, anual y diario, configura su **período predeterminado** como personalizado (ej. *Este año*, *Últimos 12 meses*, *Últimos 30 días*), según la matriz.

### Aislar el filtro de fechas del detalle

El control de rango de fechas (en la interfaz puede aparecer como *control de período*) afecta por defecto a los gráficos de la página. Para que solo afecte al detalle:

1. Selecciona el control de fechas y todos los gráficos/tablas del detalle.
2. Usa **Organizar > Agrupar**. Un control dentro de un grupo solo filtra los componentes de ese grupo.
3. Deja fuera del grupo las tarjetas y gráficos mensuales, anuales y diarios.

### Comercial y cliente sobre todo

- Los controles de comercial y cliente (listas desplegables) van **fuera de cualquier grupo**, para que afecten toda la página.
- Si deben aplicarse en todas las páginas, conviértelos a **nivel de informe**.
- Verifica que cada gráfico use una fuente que contenga el campo del filtro. Si un gráfico usa una **combinación de datos**, el campo de comercial o cliente debe estar incluido en esa combinación; si no, el filtro no lo afecta.
- Si los campos tienen nombres distintos entre fuentes, el filtro puede no aplicarse a todas: revísalo y repórtalo.

### Filtros adicionales

Para cada filtro extra, define en la matriz a qué componentes afecta y aplícalo con la misma lógica (página completa, grupo o nivel de informe).

## Pruebas obligatorias en modo de visualización

- [ ] Cambiar el rango de fechas: solo cambia el detalle; mensual, anual y diario se quedan igual.
- [ ] Elegir un comercial: cambian indicadores generales y detalle.
- [ ] Elegir un cliente: cambian indicadores generales y detalle.
- [ ] Combinar comercial + cliente + fechas: las cifras siguen cuadrando con Google Sheets.
- [ ] Ningún gráfico queda vacío o se descuadra de forma inesperada al filtrar.
- [ ] Repetir en cada página si los filtros son de nivel de informe.
