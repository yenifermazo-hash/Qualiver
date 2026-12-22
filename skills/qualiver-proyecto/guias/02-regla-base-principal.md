# Fuente oficial y entorno de trabajo
La base principal identifica los datos oficiales del cliente. Registra su referencia, responsable, finalidad y tablas. Evita credenciales o enlaces firmados. Identifica por separado desarrollo, pruebas, staging y producción. Confirma el destino antes de cada cambio. Si hay dudas, suspende la escritura y pide aclaración.
**Estándar de entornos.** Producción conserva los datos oficiales. Las pruebas y migraciones de ensayo se realizan en una base independiente de producción, con conexión, credenciales y permisos separados y solo datos sintéticos. Una tabla de prueba en producción no cumple el estándar. Para hojas de cálculo usa otro archivo y una conexión de prueba. Comprueba el identificador real de destino y los permisos antes de escribir. Si faltan o coinciden, detén la escritura y solicita el entorno correcto. Desarrollo puede tener una tercera base. No copies datos reales para crearla.

 En Neon valida la migración en staging y prepara respaldo y reversión antes de cambios destructivos. Si no hay entorno de pruebas, prepara un ensayo aislado y solicita el entorno adecuado. Nunca improvises pruebas en producción. Solo el responsable autorizado promueve un cambio aprobado con evidencia, respaldo cuando aplique y plan de reversión. Para Neon respeta la aprobación de Camilo definida en codeai-qualiver.

## Cómo evitar cambios en una copia equivocada

Antes de una escritura, contrasta la tarea con el entorno y los identificadores registrados en _db.md o CONTEXT.md. Revisa también la conexión que usa la aplicación. No imprimas secretos.

- En Supabase compara el identificador del proyecto, esquema y tabla. En Neon compara el proyecto, la rama, la base y el destino de la conexión.
- En Google Sheets compara el ID del archivo y la pestaña exacta con la fuente conectada a la aplicación o tablero. Dos archivos del mismo nombre pueden tener ID distintos.
- Revisa marcadores completos separados por guiones, guiones bajos o espacios, sin distinguir mayúsculas. Desarrollo y pruebas pueden aparecer como dev, development, desarrollo, test, testing, prueba, pruebas, staging, stage, demo o sandbox. Las copias suelen incluir copy, copia, old, viejo, backup, bk, tmp o temp. Comprueba versiones como v2 cuando existan varias.
- Los sufijos _d, _t y _all son ambiguos. Solo tienen significado de entorno si el proyecto lo documenta. La ausencia de sufijos tampoco acredita producción.

Ejemplo. Si clientes_test está registrada en la base aislada de pruebas y coincide su identificador, puede usarse para el ensayo autorizado. Si el cambio se pide para producción y la conexión apunta a clientes_copy, detén la escritura, informa de la diferencia y pide el destino correcto. No renombres, borres ni redirijas objetos por tu cuenta.
