# Optimizar tokens en equipo

**Para empezar sin instalar nada**, copia el [texto para cualquier chat](PROMPT-UNIVERSAL.md), pégalo en una conversación nueva y añade tu tarea. También puedes guardarlo en las instrucciones de un proyecto si tu asistente ofrece esa opción. Funciona como guía escrita. El acceso a archivos, la ejecución de scripts y la memoria dependen de cada entorno.

## Instalar la skill

Para instalaciones locales copia la carpeta optimizar-tokens completa. Para importar como ZIP, comprime solo esa carpeta. Comprueba que SKILL.md quede directamente dentro de ella. Conserva cualquier personalización antes de actualizar.

| Entorno | Ubicación o método | Ejemplo de inicio |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | En el proyecto, .agents/skills/optimizar-tokens/ | $optimizar-tokens inicia Inventario |
| [Antigravity](https://antigravity.google/docs/skills/) | En el proyecto, .agents/skills/optimizar-tokens/ | /optimizar-tokens inicia Inventario |
| [Claude Code](https://code.claude.com/docs/en/skills) | En el proyecto, .claude/skills/optimizar-tokens/ o en ~/.claude/skills/optimizar-tokens/ para uso personal | /optimizar-tokens inicia Inventario |
| [Claude web](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Si está habilitada la ejecución de código, importa el ZIP sin descomprimir desde Plugins o Personalizar → Skills. Activa la skill. | Usa optimizar-tokens para iniciar Inventario |
| Otros asistentes, incluidos chats sin herramientas | Pega el contenido de PROMPT-UNIVERSAL.md y añade tu solicitud | Inicia Inventario |

Si compartes proyecto entre Codex y Antigravity basta una copia en .agents/skills. Evita duplicarla si ya está instalada en tu perfil. En un entorno remoto instala allí la skill o usa el texto. La instalación local no se transfiere automáticamente.

## Cambiar de asistente

1. Pide «Prepara el cambio de IA. Dame el resumen y el mensaje de continuación sin datos sensibles».
2. En el asistente nuevo activa la skill o pega el texto universal. Añade el resumen y solo los archivos autorizados que necesite. Una ruta de tu computador solo sirve si la herramienta puede acceder a ella.
3. Pide que confirme el objetivo, la última decisión y la tarea siguiente. Comprueba la respuesta antes de archivar la conversación anterior.


## Primera conversación

> Inicia el proyecto Inventario. Recomiéndame dónde guardar el contexto. Hoy necesito detectar referencias duplicadas en un Excel sin cambiar el original. Quiero una lista con las filas afectadas.

Cuando el asistente tiene acceso local, la skill propone una carpeta local por proyecto. Puedes elegir otra. Si varias personas trabajan en el mismo proyecto, usa una carpeta personal por integrante para evitar sobrescribir notas. Comparte únicamente decisiones revisadas por el canal autorizado del equipo.

| Momento | Qué escribir | Qué esperar |
| --- | --- | --- |
| Antes de adjuntar | ¿Qué parte de este PDF necesitas para comprobar el total? | Una ruta local o páginas concretas y revisión visual cuando haga falta. |
| Captura | Quiero entender este error. | Recorte con el mensaje completo, sin datos privados. |
| Video | Revisa del minuto 2 al 3, incluida la pantalla. | Transcripción del tramo y fotogramas relevantes si hay herramientas disponibles. |
| Fin del día | cierre del día | Avance breve en RETOMAR.md con la siguiente acción. |
| Viernes | cierre semanal | Consolidación de cambios verificados en CONTEXT.md y resumen actualizado. |
| Conversación extensa | prepara otro chat | Mensaje listo para pegar con el proyecto, los archivos y el próximo paso. |

## Cómo seguir en un chat nuevo

Pega el mensaje de traspaso y comprueba que el nuevo chat identifica el objetivo, la última decisión y el siguiente paso. Conserva los adjuntos que aún necesites. Después puedes archivar la conversación anterior o eliminarla si las normas de tu equipo lo permiten. Borrar es opcional.

Los avisos aparecen mientras se usa la skill. Los viernes y después de siete días se propone revisar cambios durante una sesión activa. No se instala ningún calendario ni se leen chats de otros integrantes. Si la aplicación informa del contexto ocupado, la skill propone guardar al 50 % y cambiar de chat al 80 %. Son umbrales orientativos. Sin indicador se guía por señales como pérdida de instrucciones o mezcla de tareas.

## Requisitos

El asistente puede orientar sin instalar paquetes. Para guardar localmente con el script se necesita Python 3.10 o posterior y acceso de escritura. Para PDF e imágenes se usan pypdfium2 y Pillow. El OCR usa Windows o Tesseract con español e inglés. Para transcribir se necesitan FFmpeg, openai-whisper y un modelo local de confianza. Consulta los [formatos y límites](references/archivos.md). No hay un ahorro porcentual garantizado.


Consulta [cómo crear y usar AI-Context](references/carpeta.md).
