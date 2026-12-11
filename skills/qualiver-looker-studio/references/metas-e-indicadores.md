# Metas e indicadores

## Reglas Qualiver

- Antes de construir los gráficos, **verificar si el cliente tiene metas definidas**.
- Si no hay metas, **pedirlas** antes de configurar indicadores de cumplimiento.
- **No inventar** metas, datos ni resultados. Tampoco "metas de ejemplo" para rellenar.

## Preguntas sobre metas

1. ¿Existen metas? ¿Dónde están (hoja de Sheets, documento, correo)?
2. ¿En qué nivel están definidas? (por mes, por año, por comercial, por cliente, por línea o máquina)
3. ¿Qué indicador mide cada meta? (ventas en dinero, unidades, número de pedidos…)
4. ¿Cómo se calcula el cumplimiento que el cliente espera ver? (ej. real ÷ meta)

Si las metas no están en Google Sheets, propón crear una hoja de metas con la estructura que el usuario confirme (por ejemplo AñoMes + Comercial + Meta). Las cifras las pone el cliente.

Mientras no haya metas: construye el resto del tablero, deja el espacio de cumplimiento identificado y regístralo como **pendiente** en la entrega.

## Ficha por indicador

Para cada tarjeta o gráfico, define y confirma:

| Campo | Ejemplo de qué escribir |
|---|---|
| Nombre visible | Como lo llama el cliente |
| Cálculo | Suma / conteo / promedio de **[columna real]** |
| Fuente | Archivo y hoja |
| Periodo | Mensual, anual, últimos 30 días, rango del detalle |
| Meta | Sí (fuente) / No / Pendiente |
| Filtros que lo afectan | Según la matriz de `filtros.md` |

## Indicadores que contempla el estándar

- **Indicadores principales:** los que el cliente define como clave (2–3 tarjetas anuales en tableros gerenciales).
- **Cumplimiento de metas:** real contra meta, solo con metas reales.
- **Comparaciones mensuales:** mes a mes, idealmente junto a la meta del mes.
- **Comparaciones anuales:** año actual frente al anterior, si hay datos de ambos años.
- **Seguimiento diario:** últimos 30 días.
- **Productividad:** cuando corresponda (sobre todo en producción), con la fórmula que el cliente confirme (ej. unidades por hora o por máquina).

## Cumplimiento en Looker Studio

- Une metas y datos reales con **Combinar datos**, por las columnas confirmadas (ej. AñoMes, y Comercial si la meta es por comercial). Usa el calendario como base cuando haga falta mostrar todos los meses (ver `fuentes-de-datos.md`).
- Calcula el cumplimiento como campo calculado sobre la combinación, con la fórmula acordada, y aplícale formato de porcentaje.
- Comprueba que al filtrar por comercial la meta también se filtre; si la meta no tiene comercial, avísale al usuario que el cumplimiento por comercial no es comparable.
