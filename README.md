# Skills de Qualiver

Elige solo la skill que necesites. Cada carpeta de skills contiene su propio SKILL.md y sus recursos. El equipo puede usar distintas IA y conservar el mismo método.

| Skill | Cuándo usarla |
|---|---|
| [Proyecto](skills/qualiver-proyecto/SKILL.md) | Entender el proceso, aprobar requisitos y preparar el manual. |
| [CodeAI](skills/codeai-qualiver/SKILL.md) | Revisar código, crear pruebas, preparar ramas y optimizar cargas. |
| [Dashboard](skills/qualiver-dashboard/SKILL.md) | Construir o auditar tableros en Data Studio, Power BI u otras herramientas. |
| [Manual de usuario](skills/qualiver-manual-usuario/SKILL.md) | Preparar manuales e instructivos con el diseño de Qualiver. |
| [Documento de ajustes](skills/qualiver-documento-ajustes/SKILL.md) | Preparar el PDF del cliente con la plantilla corporativa. |
| [Optimizar tokens](skills/optimizar-tokens/SKILL.md) | Extraer archivos, guardar avances o cambiar de chat. |

## Instalación

Copia la carpeta elegida en .agents/skills/ del proyecto para Codex o Antigravity, o en .claude/skills/ para Claude Code. Si ya instalaste codeAI_qualiver o qualiver-looker-studio, conserva tus personalizaciones y evita duplicados al pasarte a codeai-qualiver o qualiver-dashboard. Si la plataforma admite ZIP, comprime una sola carpeta con SKILL.md dentro. El ZIP de ajustes de la raíz se conserva para distribución.

En un chat sin instalación pega las instrucciones relevantes o el [prompt universal](skills/optimizar-tokens/PROMPT-UNIVERSAL.md). Adjunta solo las referencias necesarias. Los scripts requieren acceso al equipo y sus dependencias. No hay sincronización automática entre asistentes.

## Identidad y ejemplos

La identidad del material compartido es Qualiver. Usa «Empresa de prueba», «Inventario» y datos ficticios en ejemplos, pruebas y plantillas. Conserva los datos reales de cada proyecto fuera del repositorio. Comprueba la autoría con git var GIT_AUTHOR_IDENT y git var GIT_COMMITTER_IDENT antes de crear un commit. Revisa también las coautorías del mensaje.

## Reglas compartidas

- Producción y pruebas usan bases distintas, permisos y conexiones separados. En pruebas usa datos ficticios. Verifica el destino antes de escribir. El repositorio documenta la regla y no provisiona infraestructura.
- Camilo conserva la aprobación y fusión de los PR. Las pruebas automatizadas se generan cuando son útiles. Registra lo probado y lo que quedó pendiente.
- Usa [AI-Context](skills/optimizar-tokens/references/carpeta.md) fuera del repositorio. Al cierre pide «guarda el avance y dame el mensaje para la próxima sesión». Con medición real sugiere compactar al 50 % y cambiar de chat al 80 %. Los avisos dependen de una sesión activa.

## Comprobación local

Desde la raíz ejecuta python -m unittest discover -s tests con Python 3.10 o posterior. Las pruebas de archivos usan Pillow, pypdf y reportlab. Para la utilidad web usa node --test tests/imagen.test.mjs con Node 22 o posterior. Las pruebas usan archivos sintéticos. Automatización y calidad quedan para una segunda fase.
