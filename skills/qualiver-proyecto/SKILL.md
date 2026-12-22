---
name: qualiver-proyecto
description: Levantar el proceso del cliente, preparar o revisar el PRD, planificar la construcción y entregar el instructivo de un proyecto Qualiver.
---

# Proyecto Qualiver

**Estándar de entornos.** Producción conserva los datos oficiales. Las pruebas y migraciones de ensayo se realizan en una base independiente de producción, con conexión, credenciales y permisos separados y solo datos sintéticos. Una tabla de prueba en producción no cumple el estándar. Para hojas de cálculo usa otro archivo y una conexión de prueba. Comprueba el identificador real de destino y los permisos antes de escribir. Si faltan o coinciden, detén la escritura y solicita el entorno correcto. Desarrollo puede tener una tercera base. No copies datos reales para crearla.

**Comprobación de destino antes de escribir.** Revisa nombres de base, rama, esquema, tabla y hoja. Marcadores como `_dev`, `_test`, `_staging`, `_copy`, `_copia`, `_old`, `_backup` o `_tmp` requieren verificar el identificador real y el entorno previsto. Son indicios, no permisos. No deduzcas el entorno por `_d`, `_t` o `_all`. Si el destino no figura en la documentación o contradice la tarea, detén la escritura y pide aclaración. Para pruebas usa únicamente el destino de pruebas registrado. Nunca cambies automáticamente a producción ni borres copias.

1. Localiza CONTEXT.md, RETOMAR.md y docs/PRD.md del proyecto. Si existe CLAUDE.md, conserva sus instrucciones y evita duplicar su estado. La falta de ese archivo no implica que el proyecto sea nuevo. En un proyecto nuevo usa [la plantilla de contexto](plantillas/CONTEXT.md). Lee [inicio](guias/01-como-funciona-claude-code.md) si es necesario.
2. Aclara el proceso con [preguntas](guias/03-preguntas-de-proceso.md). Pregunta solo por vacíos. Confirma el proceso y los roles con el responsable.
3. Identifica la fuente oficial y el entorno autorizado según [guía de datos](guias/02-regla-base-principal.md). Registra las decisiones en CONTEXT.md.
4. Prepara docs/PRD.md desde [plantilla](plantillas/PRD.md) y [lista](guias/04-prd-completo.md). Incluye criterios de aceptación medibles y ejemplos. Antes de construir, confirma que el PRD esté completo y aprobado. Ante cambios de alcance, actualízalo y solicita aprobación de los cambios.
5. Construye en etapas pequeñas. Para código usa codeai-qualiver, para tableros qualiver-dashboard si están disponibles. Presenta evidencia y pide confirmación por etapa. No repitas preguntas ya resueltas.
6. Contrasta resultados con cada criterio. Documenta las diferencias y el responsable de resolverlas. Crea docs/INSTRUCTIVO.md desde [plantilla](plantillas/INSTRUCTIVO.md) y [guía](guias/05-instructivo-de-uso.md). Distingue el manual completo del PDF de ajustes al cliente.
7. Actualiza el [contexto](guias/06-claude-md-y-contexto.md). No publiques ni envíes documentos sin autorización.
