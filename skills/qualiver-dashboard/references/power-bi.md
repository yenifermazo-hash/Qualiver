# Power BI

En Power Query fija tipos, normaliza claves y perfila errores, nulos y duplicados. Retira campos innecesarios. Documenta el origen y actualización de cada consulta.

Modela ventas y metas como hechos separados. Usa dimensiones compartidas con claves únicas y relaciones uno a muchos en dirección simple salvo justificación. Para metas mensuales y detalle diario, filtra ambas tablas con una dimensión de mes y aplica el rango diario solo a las ventas de detalle. No unas las metas a cada transacción.

Ejemplo DAX ficticio para tablas ya relacionadas al mismo nivel de análisis.

    Ventas = SUM(Venta[Importe])
    Objetivo = SUM(Meta[Valor])
    Cumplimiento = DIVIDE([Ventas], [Objetivo])

Comprueba filtros e interacciones visuales. Evita eliminar todos los filtros para fijar un periodo. Preserva vendedor y cliente, y verifica el caso sin meta. Contrasta el total de la matriz con los datos fuente. Revisa visuales lentos, permisos por rol, actualización y credenciales de la conexión antes de solicitar publicación.
