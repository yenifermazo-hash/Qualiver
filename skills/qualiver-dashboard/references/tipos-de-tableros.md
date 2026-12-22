# Tipos de tableros

Qualiver trabaja con tres tipos. Identifica el tipo antes de proponer la estructura; si no es claro, pregunta.

| Pregunta | Gerencial | Diario | Producción |
|---|---|---|---|
| ¿Quién lo ve? | Gerentes y responsables | Equipo operativo/comercial, distribución diaria | Planta de trabajo |
| ¿Dónde? | Computador | Computador o celular | Televisor, computador o tableta |
| ¿Páginas? | Varias, por secciones | Una sola | Una sola, sin navegar |
| ¿Periodos? | Mensual, anual y diario | El día / periodo corto | Estado actual |

---

## A. Tablero gerencial

**Para:** gerentes y responsables de la empresa. Permite consultar información mensual, anual y diaria, con indicadores generales y análisis de detalle. Puede tener varias páginas y debe permitir navegar entre secciones como **financiera, producción, tiempos y comercial**.

### Distribución estándar (Regla Qualiver)

En cada página o sección gerencial, de arriba hacia abajo:

1. **Seguimiento mensual:** comportamiento mes a mes, con comparación contra metas cuando existan.
2. **Información anual:** entre **dos y tres tarjetas** con los indicadores principales, y gráficos de barras.
3. **Seguimiento diario:** comportamiento de los **últimos 30 días**.
4. **Filtros principales:** rango de fechas, comercial o vendedor, y cliente.
5. **Detalle:** tablas y gráficos con información específica.

Comportamiento obligatorio:

- Los indicadores mensuales y anuales **conservan su periodo** y no cambian con el filtro de fechas del detalle.
- Los filtros de comercial y cliente afectan **tanto** los indicadores generales **como** el detalle.

(Cómo lograrlo en Looker Studio: ver `filtros.md`.)

### Navegación

- Una página por sección (ej. Comercial, Financiera, Producción, Tiempos), con nombres claros.
- Navegación visible entre páginas (menú de páginas del informe o botones), igual en todas.
- Mismo encabezado y filtros en la misma posición en cada página (ver `diseno-visual.md`).

---

## B. Tablero diario

**Para:** consultas frecuentes y distribución diaria (por ejemplo, envío programado cada mañana).

### Reglas Qualiver

- Toda la información relevante en **una sola página**.
- Los indicadores importantes se ven en **una sola pantalla**, sin desplazamientos innecesarios.
- Presenta información puntual de la operación: por ejemplo **eventos, canales y resultados por comercial** (según los datos que tenga el cliente).

### Distribución sugerida

1. Encabezado con logo, título y fecha consultada.
2. Fila de tarjetas con los indicadores clave del día.
3. Gráficos de apoyo (por canal, por comercial, por tipo de evento…).
4. Una tabla corta de detalle solo si cabe sin desplazamiento.

Si el contenido no cabe, prioriza con el usuario qué se queda; no lo resuelvas agregando una segunda página sin preguntar.

---

## C. Tablero de producción

**Para:** plantas de trabajo; se ve en televisores, computadores o tabletas.

### Reglas Qualiver

- La información se ve **de inmediato**, sin navegar entre páginas.
- Tamaño y distribución adaptados a la pantalla donde se mostrará (pregunta cuál es).
- Puede incluir, según los datos del cliente: **trabajos pendientes, trabajos en proceso, máquinas, referencias, unidades, duración y productividad**.

### Distribución sugerida

1. Encabezado compacto (logo, nombre de la planta o línea, fecha y hora de actualización si está disponible).
2. Tarjetas grandes con los totales que la planta necesita ver de un vistazo (ej. pendientes, en proceso, unidades del día).
3. Estado por máquina o por proceso.
4. Tabla de trabajos (referencia, unidades, máquina, duración) si cabe en pantalla.

### A confirmar siempre

- Cada cuánto debe actualizarse la información en pantalla y cada cuánto se actualiza el Google Sheets de origen. Revisa la **actualización de datos** (frescura) de la fuente en Looker Studio y valida con el usuario que el comportamiento en la pantalla real sea el esperado; anótalo como pendiente si no se ha probado.
- Tamaño de letra legible a la distancia a la que estarán los operarios.
