# Continuidad local

Usa primero la carpeta indicada por el integrante. Si no la dio, busca el proyecto exacto en ~/AI-Context, en AI-Context del espacio actual o en ~/Desktop/Proyectos/AI-Context si existe. Para un proyecto nuevo propone ~/AI-Context/<proyecto> fuera del repositorio de la skill. No asumas una unidad, empresa o cuenta específica. Si la carpeta es compartida, mantén notas personales separadas y solo edita una base común con autorización explícita. Si hay varios candidatos pregunta cuál. Sin proyecto confirmado, da un resumen en el chat. Conserva separados los clientes. Para una consulta de solo lectura, no escribas. No sincronices con Drive.

Ejecuta desde la carpeta de la skill con Python 3.10 o posterior.

    python scripts/contexto.py "RUTA_PROYECTO"

Solo añade --percent 75 si el entorno o usuario aporta ese porcentaje **ocupado** real de la ventana actual. Distingue cuota de uso, memoria persistente y ventana de contexto. Si el indicador es de espacio restante, resta a 100. No infieras ocupación por turnos o tamaño de adjuntos.

Lee RETOMAR.md si existe, después las secciones necesarias de CONTEXT.md y las convenciones pertinentes de _global.md. Verifica discrepancias contra los archivos actuales. Si revisar_avances es verdadero, verifica si hubo novedades. Si revisar_base es verdadero y hay cambios duraderos, pregunta una vez por sesión si consolidar en CONTEXT.md. Si ya se pidió, integra cambios puntuales, preserva historial y comprueba el resultado. La antigüedad por sí sola no indica cambios.

Tras decisiones, entregas, bloqueos importantes, cambio de fase o petición de cierre, prepara en work/ una nota UTF-8 de hasta 15 líneas y 1800 caracteres. Incluye objetivo, restricciones vigentes, hechos comprobados, decisiones y motivo, rutas relativas, pendientes sin perder los anteriores y siguiente acción concreta. Omite secretos, identificadores sensibles y transcripciones. Si nada cambió, evita reescribir. Guarda con la revisión obtenida al leer, incluso si dice nuevo.

    python scripts/contexto.py "RUTA_PROYECTO" --save "RUTA_NOTA" --revision REVISION

Verifica el resultado. Si hubo edición concurrente, vuelve a leer y concilia. Si ya existe un RETOMAR.md ajeno o no se pudo guardar, entrega la nota sin sobrescribirlo. Nunca declares que se guardó si falló.

A partir del 50 % guarda avances relevantes y sugiere compactar una sola vez tras verificar el guardado. Usa /compact solo si está disponible. Si ya se alcanzó el 80 %, prioriza el traspaso. Al 80 %, ante compactaciones repetidas, confusión de proyectos, pérdida de requisitos o una fase nueva tras mucho material, sugiere una sola vez al terminar el paso actual «Te recomiendo abrir otro chat. Para continuar pega esto…». Da una instrucción autónoma con el resumen incorporado, archivos necesarios y próxima acción. Si falta medición, explica la señal observada. Ofrece conservar o archivar el chat anterior tras comprobar la continuidad. No interrumpas tareas ni exijas borrar nada.
