# Guía de AI-Context

Ejemplo ficticio de Qualiver para «Empresa de prueba». El proyecto se llama Inventario. Usa datos sintéticos en cualquier ejemplo que se comparta.

Acuerda una raíz local privada fuera de Git y de carpetas compartidas. Si ya hay una, reutilízala. Desde la carpeta de esta skill con Python 3.10 o posterior ejecuta solo tras confirmar la ubicación.

    python scripts/iniciar.py "~/AI-Context" "Inventario"

La primera ruta es la raíz y la segunda es un nombre, no una ruta. Puedes repetir el comando sin reemplazar notas. La carpeta se organiza así.

| Ubicación | Uso |
|---|---|
| _global.md | Preferencias comunes sin datos de clientes. |
| _skills.md, _ajustes.md | Inventario y configuración local. Abre solo lo necesario. |
| _plantilla-proyecto.md, _prompts-guia.md | Estructura orientativa y solicitudes para iniciar o cerrar. |
| Inventario/CONTEXT.md | Alcance, decisiones y rutas de documentación. |
| Inventario/_db.md | Identificadores de entornos separados, tablas y relaciones. Sin secretos. |
| Inventario/HISTORIAL.md | Hitos duraderos con fecha y motivo. |
| Inventario/docs y referencias | Documentos de trabajo y fuentes permitidas. |
| Inventario/RETOMAR.md | Se crea en el primer cierre con avances reales mediante contexto.py. |

Para cambiar de asistente usa «Retoma Inventario. Lee RETOMAR.md y el contexto relevante. Confirma la última decisión y el siguiente paso». Si el chat no puede leer el equipo, copia el resumen revisado y solicita una nota Markdown para guardarla. No mezcles clientes ni cargues toda la raíz.
