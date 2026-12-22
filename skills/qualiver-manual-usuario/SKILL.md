---
name: qualiver-manual-usuario
description: Crear manuales de usuario e instructivos PDF con identidad Qualiver, pasos numerados, capturas, preguntas frecuentes e índice. Usar para explicar cómo utilizar una aplicación o proceso.
---

# Manuales de Qualiver

En los ejemplos de Qualiver usa únicamente datos ficticios y «Empresa de prueba». No incluyas referencias de otros clientes.

Para informes de cambios usa qualiver-documento-ajustes. Para enseñar un procedimiento, utiliza esta plantilla independiente.

1. Confirma el alcance con el material del proyecto activo. Recupera nombre, público, fecha, tareas, roles y rutas de pantalla. Consulta solo los datos relevantes y pregunta por lo imprescindible que falte. Separa las acciones por rol y respeta los permisos.
2. Redacta instrucciones breves de usted. En cada paso indica acción, ubicación y resultado visible. No inventes botones, datos, capturas ni contactos. Omite lo que no se pueda comprobar. Conserva una versión Markdown si la entrega del proyecto lo requiere.
3. En una carpeta del proyecto crea un JSON UTF-8 siguiendo [el ejemplo](ejemplo/manual.json). Sustituye todos los datos y textos de muestra. Usa solo imágenes autorizadas de ese proyecto, sin credenciales ni datos personales innecesarios. No guardes los documentos de clientes dentro de la skill.
4. Desde la carpeta de la skill, con Python 3.10 o posterior, ReportLab y Pillow, ejecuta el generador con rutas de entrada y salida del proyecto.

    python scripts/manual.py "ruta/manual.json" "ruta/Manual.pdf"

5. Revisa la portada, índice, enlaces, pies de foto, numeración, legibilidad y márgenes al renderizar. Si una página rebasa el área útil, mueve el bloque completo a la siguiente página. Genera en una ruta nueva. Sin herramientas entrega el texto y el JSON e indica que el PDF sigue pendiente.

## Composición

El generador crea una portada y una página por lista de bloques de paginas. Conserva el logotipo de Qualiver, Montserrat, A4, encabezados, degradados y acentos naranjas. La portada admite tipo «Instructivo» o «Manual de usuario», aplicacion, titulo, subtitulo, publico, fecha y opcionalmente claves como lista de hasta tres pares de etiqueta y valor breves. Usa una o dos líneas de título. Cada bloque es una lista JSON.

- ["indice"] genera enlaces a todos los bloques titulo. Inclúyelo una vez si aporta navegación.
- ["titulo","Nombre de la sección"] y ["texto","Explicación"] abren una sección.
- ["paso","Acción concreta","Ubicación y resultado"] numera los pasos de forma continua.
- ["captura","imagenes/pantalla.png","Resultado visible"] conserva proporciones y añade pie numerado. Usa una ruta relativa al JSON. Omite el bloque si falta la imagen.
- ["tarjetas",[["Objetivo","Texto breve"],["Alcance","Texto breve"]]] admite de una a tres tarjetas.
- ["consejo","Importante","Advertencia"] o ["nota","Soporte","Indicación"] destacan información.
- ["tabla",[["Pregunta","Respuesta"],["Duda","Solución"]]] crea una tabla de dos columnas.
- ["ejemplo","Texto que el usuario puede copiar"] destaca un ejemplo.

La carpeta recursos contiene el logotipo y los pesos de Montserrat con su licencia OFL. El generador funciona sin descargar recursos externos.
