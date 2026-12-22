---
name: codeai-qualiver
description: Desarrollo Qualiver, refactorización, pruebas automatizadas, carga de imágenes o PDF, Postgres, migraciones, ramas, commits y revisión previa al envío.
---

# codeAI_qualiver · cómo escribimos código en Qualiver

**Estándar de entornos.** Producción conserva los datos oficiales. Las pruebas y migraciones de ensayo se realizan en una base independiente de producción, con conexión, credenciales y permisos separados y solo datos sintéticos. Una tabla de prueba en producción no cumple el estándar. Para hojas de cálculo usa otro archivo y una conexión de prueba. Comprueba el identificador real de destino y los permisos antes de escribir. Si faltan o coinciden, detén la escritura y solicita el entorno correcto. Desarrollo puede tener una tercera base. No copies datos reales para crearla.

**Comprobación de destino antes de escribir.** Revisa nombres de base, rama, esquema, tabla y hoja. Marcadores como `_dev`, `_test`, `_staging`, `_copy`, `_copia`, `_old`, `_backup` o `_tmp` requieren verificar el identificador real y el entorno previsto. Son indicios, no permisos. No deduzcas el entorno por `_d`, `_t` o `_all`. Si el destino no figura en la documentación o contradice la tarea, detén la escritura y pide aclaración. Para pruebas usa únicamente el destino de pruebas registrado. Nunca cambies automáticamente a producción ni borres copias.

Complementa a la skill `qualiver-proyecto` (proceso, PRD, instructivo). Esta se ocupa del código: nombres en la base de datos, ramas, pull requests y secretos.

Se trabaja paso a paso: El asistente muestra lo que hizo y **espera confirmación** antes de seguir. Lenguaje claro, sin tecnicismos innecesarios. El asistente hace solo lo que se le pide.

---

## Antes de implementar

Busca componentes, consultas, validadores y utilidades existentes por nombre y comportamiento. Reutiliza si el contrato coincide. Extrae lógica compartida cuando evita duplicación real sin acoplar módulos independientes. Para cargas consulta [archivos](guias/03-archivos.md).
Para cambios funcionales, crea pruebas con el marco del proyecto cuando sea viable. Cubre un caso normal, un límite y el fallo corregido. Aísla integraciones con dobles o la base de pruebas. Ejecuta solo pruebas autorizadas y resume resultados o impedimentos. La ausencia de una suite no bloquea por sí sola un PR. El ensayo de migraciones en la base separada sí es necesario antes de producción.

## 1. Nombres en la base de datos

Hay **dos formas** de nombrar, según dónde viva el dato:

| Dónde | Forma | Ejemplo |
|---|---|---|
| AppSheet y Google Sheets | `NombreColumna_Tabla` | `FechaIngreso_Pacientes`, `ID_Pacientes` |
| **Postgres (Neon, Supabase)** | **minúsculas con guion bajo, en español** | `pacientes.fecha_ingreso`, `pacientes.id` |

**Por qué en Postgres no se usa `NombreColumna_Tabla`:** Postgres convierte todo a minúsculas salvo que el nombre vaya entre comillas. Con mayúsculas hay que escribir `"FechaIngreso_Pacientes"` con comillas en cada consulta, cada regla de acceso y cada migración. Si se olvidan una sola vez, falla. Además las herramientas (Supabase, Neon, generadores de tipos) esperan minúsculas.

Las reglas completas, con ejemplos, están en `guias/01-nombres-en-postgres.md`. Resumen:

- Tablas en plural: `personas`, `mensajes`, `pasos_programa`.
- Llave primaria: `id`.
- Referencias: singular de la tabla + `_id`: `persona_id`, `coach_id`.
- Fecha con hora: termina en `_en` (`creado_en`, `respondido_en`). Solo fecha: empieza por `fecha_` (`fecha_ingreso`).
- Sí o no: se lee como pregunta (`es_activo`, `asistio`).
- Toda tabla lleva: `id`, `creado_en`, `creado_por`, `modificado_en`.
- Sin tildes ni eñes en los nombres (`anio`, no `año`).
- Nunca se repite el nombre de la tabla en la columna: `dosis`, no `dosis_suplementos`.
- Una sola palabra por concepto en todo el sistema.

**Antes de crear una tabla:** debe estar en el modelo de datos aprobado del proyecto. No se inventan tablas ni columnas. Si falta algo, se pregunta.

---

## 2. Ramas de la base de datos (Neon)

Los proyectos en Neon tienen ramas, como las de Git:

| Rama | Para qué |
|---|---|
| `production` | La que usa el cliente. Solo recibe cambios ya probados |
| `staging` | Donde se prueba y se hacen las demos |

- La rama de trabajo de cada proyecto queda escrita en su `CLAUDE.md`. Si no está, se pregunta antes de tocar nada.
- Todo cambio de estructura es una **migración** (archivo `.sql` numerado en `db/migrations/` o `supabase/migrations/`). Nada se cambia a mano sin su migración.
- Una migración se aplica **primero en `staging`**. A `production` la lleva Camilo cuando está aprobada.
- Una migración ya aplicada no se edita: se corrige con otra nueva.
- Antes de una migración que borra o cambia datos, se crea una rama de respaldo en Neon.
- CLI de Neon: usar siempre `npx neon@4.7.0` (la 4.8.0 está rota en npm).

---

## Revisión previa al envío

Aplica [ramas y commits](guias/02-ramas-y-pull-requests.md). Revisa archivos nuevos, diferencias preparadas y commits salientes. Busca archivos de entorno, tokens, claves privadas, volcados y URLs firmadas también en documentación y paquetes. Usa el detector de secretos del proyecto si existe. No imprimas valores. Si detectas secretos, detén el envío, informa solo ruta y tipo, solicita retirada y rotación. No envíes cambios sin autorización.

## 3. Pull requests: solo Camilo aprueba

1. Nadie escribe directo en `main`.
2. Cada tema va en su propia rama corta: `feat/inicio-sesion`, `db/tabla-mensajes`, `fix/alerta`.
3. Al terminar, se prepara un **pull request** hacia `main` con la plantilla del repositorio.
4. **Solo Camilo revisa, aprueba y une** el pull request. Nadie más lo une, aunque tenga permiso.
5. Mientras se aprueba, el cambio **se ve en el localhost** de quien lo hizo. No hay que esperar la aprobación para probarlo.

### Ver los cambios en el localhost (Windows, Símbolo del sistema)

```bash
cd <carpeta-del-proyecto>
git pull
npm install
npm run dev
```

Si el puerto 3000 está ocupado por otro proyecto: `npm run dev -- -p 4321` y abrir `localhost:4321`. Detalle en `guias/02-ramas-y-pull-requests.md`.

---

## 4. Secretos

- Claves, contraseñas y cadenas de conexión **nunca** van en el código, en la documentación, en capturas ni en el chat.
- Viven en `.env.local` (que está en `.gitignore`) y en las variables del servidor (Vercel, EasyPanel).
- `.env.example` lleva solo los nombres, sin valores.
- Si una clave se pega en un chat o se sube por error: se cambia de inmediato.

---

## 5. Seguridad mínima en cada cambio

- Los permisos se aplican en el servidor o en la base, nunca solo en la pantalla.
- Cada entrada se valida antes de guardarla.
- Si el proyecto lleva auditoría, todo cambio sobre datos de una persona deja su registro.
- Los datos de prueba se inventan. Nunca datos reales fuera de `production`.
