---
name: qualiver-dashboard
description: Crear o auditar tableros Qualiver en Data Studio (antes Looker Studio), Power BI y otras herramientas. Validar combinaciones, filtros, metas, indicadores y publicación.
---

# Tableros Qualiver

Identifica herramienta, audiencia, decisión que debe apoyar y periodicidad. Mantén el estándar visual del cliente y el tipo de tablero gerencial, diario o de producción. Consulta [diseño](references/diseno-visual.md) y [tipos](references/tipos-de-tableros.md). Las instrucciones de interfaz y conectores específicos aplican solo a su plataforma.

1. Inventaría fuentes aprobadas, columnas reales, granularidad, unidades y frecuencia de actualización. No inventes metas, fórmulas ni relaciones. Usa calendario para fechas sin actividad. Respeta la regla de Google Sheets en Data Studio.
2. Define para cada indicador fórmula, denominador, periodo, meta y filtros. Los filtros de comercial y cliente afectan todo. El rango del detalle no debe recortar indicadores mensuales o anuales. Verifica por separado el periodo de referencia.
3. Para unir fuentes usa [combinaciones](references/combinaciones.md). Para Data Studio aplica el [flujo original](references/data-studio.md) con sus ocho referencias. Para Power BI usa [modelo y medidas](references/power-bi.md). En otras herramientas adapta las reglas comunes a capacidades comprobadas.
4. Antes de construir presenta la ficha con objetivo, tipo, audiencia, fuentes, páginas, indicadores, filtros, actualización, identidad y permisos. Espera aprobación. Si algo se aparta del estándar, señálalo como sugerencia y solicita autorización.
5. Audita resultados contra la fuente con el mismo corte y filtros. Comprueba detalle, total, periodo vacío y permiso de lector. Para rendimiento compara los mismos filtros antes y después, reduce columnas y cálculos repetidos y mide el tiempo. No declares una mejora sin datos.
6. Entrega ficha, diferencias, evidencia, limitaciones y pendientes. No publiques ni programes envíos sin autorización. Conserva el alcance de acceso solicitado.
