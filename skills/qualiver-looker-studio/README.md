# qualiver-looker-studio

Skill de Claude Code con el estándar de Qualiver para construir, revisar y publicar tableros de Looker Studio.

## Estructura

```
qualiver-looker-studio/
├── SKILL.md                         # Reglas, flujos y formato de entrega
├── README.md                        # Este archivo (instalación y uso)
└── references/
    ├── fuentes-de-datos.md          # Google Sheets, inventario, hoja de calendario
    ├── diseno-visual.md             # Público, tamaño de pantalla, colores, logo
    ├── tipos-de-tableros.md         # Gerencial, diario, producción
    ├── filtros.md                   # Filtros y cómo aislar periodos
    ├── metas-e-indicadores.md       # Metas, cumplimiento, productividad
    ├── publicacion.md               # Permisos, enlaces, envíos, PDF, inserción
    ├── validacion-y-auditoria.md    # Validación y lista de auditoría
    └── ejemplos-de-uso.md           # Cómo pedir creación y revisión
```

## Cómo activarla

**En Claude Code**

- Para un solo proyecto: copia la carpeta `qualiver-looker-studio` en `.claude/skills/` dentro del proyecto.
- Para todos tus proyectos: cópiala en `~/.claude/skills/`.
- Reinicia Claude Code. La Skill se activa sola cuando pides algo de tableros de Looker Studio, o puedes llamarla por su nombre: `/qualiver-looker-studio`.

**En Claude (app web o escritorio)**

- Sube el archivo `qualiver-looker-studio.skill` (o un .zip de la carpeta) en la sección de Skills de tu configuración, si tu organización lo permite.

## Cómo usarla

Pide lo que necesitas en lenguaje normal, por ejemplo:

- "Crea un tablero gerencial para [cliente]; los datos están en [enlace del Sheets]."
- "Revisa este tablero con el estándar Qualiver."

Más ejemplos en `references/ejemplos-de-uso.md`.

## Cambiar el estándar

Las reglas de esta Skill son la metodología de Qualiver. Cualquier cambio a estos archivos debe aprobarlo el equipo antes de hacerse.
