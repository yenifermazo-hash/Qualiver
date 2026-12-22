# Inicio y cierre de sesiones

Aplica solo la sección pertinente. No repitas el mismo aviso en cada turno.

## Inicio

Identifica un único proyecto y sigue [continuidad](continuidad.md) para ubicar su contexto. Si aún no existe, sugiere «Crea una carpeta local para conservar las decisiones y poder cambiar de chat. Propongo AI-Context/<proyecto>. ¿La preparo ahí?». Si ya autorizó la inicialización y la ruta es inequívoca, procede sin volver a preguntar.

Para una estructura completa sigue [carpeta local](carpeta.md). Solo si se quiere un CONTEXT.md mínimo, desde la skill ejecuta con ruta absoluta confirmada, sin interpolar nombres sin validar ni aceptar rutas que salgan del directorio elegido.

    python scripts/contexto.py "RUTA_PROYECTO" --init

Completa CONTEXT.md con hechos conocidos. Deja lo incierto como pendiente. Mantén en él la información estable y reserva RETOMAR.md para los avances recientes. No copies conversaciones, archivos pesados ni credenciales. Si no hay acceso local, entrega un bloque listo para guardar.

Para retomar, confirma brevemente qué se terminó y qué sigue. Si base_mas_reciente es verdadero, concilia la base con la nota antes de actuar. Pregunta solo por información decisiva que falte. Cuando pidan cómo empezar, adapta esta fórmula al caso real.

> Aplica la guía de optimización de tokens. Proyecto [nombre y ruta]. Hoy quiero [resultado]. Usa [archivos o secciones]. Respeta [restricción]. Estará listo cuando [prueba o criterio].

## Cierre del día o del hito

Al oír «terminamos por hoy» o «actualiza contexto», o al terminar un avance importante, guarda y verifica la nota según [continuidad](continuidad.md). Si no hay cambios, evita otra copia. Indica qué quedó guardado, dónde y qué sigue. No anuncies que un día terminó solo por la hora.

## Viernes o cierre semanal

Si se confirma el viernes local o revisar_base es verdadero y hay novedades, ofrece una vez consolidar la semana. Si pidieron «cierre semanal», procede aunque sea otro día. Trabaja únicamente en el proyecto activo. Revisa las diferencias desde el último resumen, integra en CONTEXT.md las decisiones estables verificadas y los pendientes vigentes, conserva el historial y actualiza RETOMAR.md con lo necesario para continuar. Verifica ambos archivos. Si falta evidencia, especifica qué días o tareas no pudiste comprobar. No dupliques el recordatorio si ya se hizo el cierre.

## Cambio de chat

Si el usuario quiere limpiar o la conversación dificulta seguir el objetivo, termina el paso en curso y guarda el avance. No esperes una cifra para avisar si ya hubo confusión o repeticiones. Si solo cambió la fecha y la tarea sigue clara, no fuerces la transición.

Ejemplo adaptable, solo tras verificar el guardado:

> Este chat ya mezcla varias fases. Te recomiendo abrir uno nuevo. Pega «Retoma [ruta]. Lee RETOMAR.md y las secciones relevantes de CONTEXT.md. Confirma [decisión] y continúa con [acción]». Cuando compruebes que recuperó el objetivo y los pendientes, puedes archivar el anterior o borrarlo si conservaste lo necesario y tu equipo lo permite.

Si el usuario desea borrar, recuerda que es opcional y que debe conservar primero los adjuntos, datos y decisiones imprescindibles. Si hay un recordatorio ligado a ese chat, recomienda revisar su continuidad antes de eliminarlo. Nunca presentes borrar como requisito para liberar el contexto del chat nuevo. Si no se guardó la nota, incluye el resumen completo en el mensaje de traspaso.
