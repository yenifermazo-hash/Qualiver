# Diseño e identidad visual

## Reglas Qualiver

- Identificar el **propósito** del tablero y su **público** antes de diseñar.
- Adaptar tamaño, ancho y alto al **dispositivo** donde se verá.
- Usar los **colores corporativos** y el **logotipo** del cliente.
- Extraer los colores desde el logo o una imagen del cliente cuando no haya una paleta definida.
- Mantener la **misma apariencia en todas las páginas** del informe.

## 1. Propósito y público

Pregunta (si no está claro):

- ¿Qué decisión o seguimiento debe permitir el tablero?
- ¿Quién lo va a ver? (gerencia, comerciales, jefe de planta, operarios…)
- ¿Con qué frecuencia lo consultan? (diario, semanal, mensual, permanente en pantalla)

El público define el tipo de tablero (ver `tipos-de-tableros.md`) y el nivel de detalle.

## 2. Tamaño según el dispositivo

Se configura en **Archivo > Configuración del tema y diseño** (panel *Tema y diseño* > *Diseño* > *Tamaño del lienzo*). Confirma con el usuario el dispositivo principal:

| Dispositivo | Orientación del lienzo | Notas |
|---|---|---|
| Computador | Horizontal (16:9) | Tamaño habitual para tableros gerenciales. |
| Televisor | Horizontal (16:9), lienzo de la proporción de la pantalla | Letras y cifras grandes; sin desplazamiento. |
| Tableta | Horizontal o vertical según cómo la usen | Botones y filtros con espacio suficiente para tocar. |
| Celular | Vertical, ancho angosto | Pocas tarjetas por fila; prioriza lo esencial. |

Si el usuario conoce la resolución exacta de la pantalla (sobre todo en televisores de planta), usa un tamaño personalizado con esa proporción.

## 3. Colores y logotipo

1. Pide el logotipo del cliente y, si existe, su manual de marca o colores en código (ej. #1A3C6E).
2. Si solo hay logo, usa **Tema y diseño > Extraer tema de la imagen** para obtener la paleta, y muestra los colores resultantes al usuario para confirmarlos.
3. Define y deja anotados:
   - Color principal (encabezados, barras principales).
   - Color secundario (comparaciones, metas).
   - Color de alerta y color de cumplimiento, si se usan.
   - Fondo y color de texto.
4. Coloca el logo en el encabezado de cada página, en la misma posición.

## 4. Uniformidad entre páginas

- Mismo encabezado en todas las páginas: logo, título del tablero, nombre de la página.
- Mismos filtros en la misma posición en cada página donde aparezcan.
- Mismo estilo de tarjetas (tamaño, tipografía, colores) y de gráficos.
- Para elementos que se repiten en todas las páginas (encabezado, logo, filtros generales), usa la opción de convertir el componente a **nivel de informe**, así se cambian una sola vez.
- Usa el tema del informe para colores y fuentes, en lugar de dar formato componente por componente.
