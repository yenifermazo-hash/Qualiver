# 01 · Nombres en Postgres (Neon y Supabase)

## La regla

En Postgres todo va en **minúsculas, con guion bajo y en español**.
`NombreColumna_Tabla` se sigue usando en AppSheet y Google Sheets, nunca en Postgres.

## Tabla de reglas

| Qué | Regla | Ejemplo |
|---|---|---|
| Tablas | Plural, minúsculas, guion bajo | `personas`, `mensajes`, `pasos_programa` |
| Columnas | Minúsculas, guion bajo, sin repetir el nombre de la tabla | `fecha_ingreso`, no `fecha_ingreso_personas` |
| Llave primaria | `id` | `personas.id` |
| Referencias | Singular de lo que apunta, más `_id` | `persona_id`, `coach_id`, `conversacion_id` |
| Fechas con hora | Terminan en `_en` | `creado_en`, `respondido_en`, `firmado_en` |
| Solo fecha | Empiezan por `fecha_` | `fecha_ingreso`, `fecha_plan` |
| Sí o no | Se leen como pregunta | `es_activo`, `conoce_precio`, `asistio` |
| Columnas de toda tabla | Siempre las mismas cuatro | `id`, `creado_en`, `creado_por`, `modificado_en` |
| Tildes y eñes | No se usan | `anio` o `periodo`, nunca `año` |
| Valores de estado | Texto en minúsculas, sin espacios | `'pendiente'`, `'en_curso'`, `'cerrada'` |
| Funciones, políticas e índices | Minúsculas, guion bajo, dicen qué hacen | `coach_ve_sus_pacientes`, `idx_mensajes_conversacion_id` |

## De AppSheet a Postgres

| AppSheet / Sheets | Postgres |
|---|---|
| Tabla `Pacientes` | `pacientes` |
| `ID_Pacientes` | `pacientes.id` |
| `Nombre_Pacientes` | `pacientes.nombre` |
| `FechaIngreso_Pacientes` | `pacientes.fecha_ingreso` |
| `Coach_Pacientes` (referencia) | `pacientes.coach_id` |
| `Creado_Pacientes` | `pacientes.creado_en` |
| `Creador_Pacientes` | `pacientes.creado_por` |
| `Modificado_Pacientes` | `pacientes.modificado_en` |
| `Activo_Usuarios` (sí/no) | `usuarios.es_activo` |

## Ejemplo de tabla

```sql
create table suplementos (
  id uuid primary key default gen_random_uuid(),
  persona_id uuid not null references personas(id),
  nombre text not null,
  dosis text,
  fecha_inicio date,
  fecha_fin date,
  creado_en timestamptz not null default now(),
  creado_por uuid references usuarios(id),
  modificado_en timestamptz not null default now()
);
```

## Fechas

Se guardan siempre con zona horaria (`timestamptz`, en UTC) y se muestran en la zona de cada persona.

## Errores comunes

| Mal | Bien | Por qué |
|---|---|---|
| `"FechaIngreso"` | `fecha_ingreso` | Mayúsculas obligan a usar comillas siempre |
| `dosis_suplementos` | `dosis` | La tabla ya dice de qué es |
| `paciente` (tabla) | `pacientes` | Las tablas van en plural |
| `activo` | `es_activo` | Un sí/no se lee como pregunta |
| `fecha_creacion` | `creado_en` | Lleva hora: termina en `_en` |
