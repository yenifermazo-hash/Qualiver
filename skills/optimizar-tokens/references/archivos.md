# Antes de adjuntar

Da un solo consejo que ayude al siguiente paso. Si piden orientación general ofrece estos ejemplos.

- **PDF**. «Dime qué buscas y en qué páginas. Si está en tu equipo, pásame la ruta. Puedo revisar el índice y extraer solo la sección necesaria». Para revisiones completas trabaja por bloques y controla las páginas cubiertas. Verifica las tablas y figuras relevantes.
- **Imagen**. «Para leer un error, comparte el recorte del mensaje con su encabezado y oculta los datos privados». Usa OCR en el original para texto pequeño. Para diseño general usa una vista reducida.
- **Video**. «Indica el minuto del problema y si importa la voz, la pantalla o ambas». Para un tramo usa ffmpeg -ss 00:02:00 -i "video.mp4" -t 30 -vn -ar 16000 -ac 1 -n "tramo.wav" y suma el desplazamiento al citar. Para una demostración revisa imágenes antes y después de cada acción. Evita extraer todos los cuadros.
- **Varios archivos**. Sugiere una carpeta local, comprueba versiones y duplicados. No presupongas que comprimir en ZIP baja el consumo del modelo.

# Procesamiento local

Si puedes ejecutar Python, usa el intérprete disponible con las dependencias necesarias. Ejemplo para macOS, Linux o un entorno aislado con acceso al archivo, desde la carpeta de la skill.

    python3 scripts/media.py "/ruta/archivo.pdf" --info
    python3 scripts/media.py "/ruta/archivo.pdf" --pages 2-4 --out "/ruta/nueva"

Sin acceso al archivo pide solo las páginas o el fragmento necesario. En PowerShell puedes usar el siguiente ejemplo si tienes el intérprete de Codex o sustituir $py por la ruta de tu Python. Define $skill con la ruta absoluta de esta skill, $archivo con el original y $destino con una carpeta nueva dentro de work. Desde el proyecto ejecuta

    $py = "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
    & $py "$skill/scripts/media.py" "$archivo" --info
    & $py "$skill/scripts/media.py" "$archivo" --out "$destino"

Para otros equipos usa Python 3.10+ con los módulos necesarios. No reinstales por sesión ni subas archivos a servicios externos. Usa rutas absolutas. Nunca sustituyas el original. Si el destino existe elige otro. Para buscar, usa rg -F -n -C 2 -m 8 --max-columns 300 -- "dato" "salida.md" y amplía si se requiere. No confundas falta de resultados con ausencia de datos.

- PDF con pypdfium2 y Pillow. Añade --pages 3-8 o --pages 3. OCR por página con menos de 50 caracteres. Si hay capturas junto a texto nativo usa --ocr en esas páginas, contrasta cifras y elimina duplicados al interpretar. Código 2 indica páginas por verificar. Si hay fallos, revisa visualmente las páginas necesarias o declara las lagunas. Comprueba tablas, firmas y gráficos en el original.
- PNG, JPG, WebP y similares usan OCR de Windows con idioma del perfil o Tesseract spa+eng fuera de Windows. Para un vistazo visual usa --preview en imágenes, copia JPEG de hasta 1200 px, primer cuadro, fondo blanco. Verifica legibilidad. No la uses para texto diminuto ni para medir color o transparencia.
- DOCX, XLSX, PPTX requieren python-docx, openpyxl, python-pptx. Extracción básica de párrafos y tablas de Word, fórmulas y filas de Excel, texto de formas de PowerPoint. Verifica orden, objetos, notas, celdas y cálculos en el original si importan. Para grandes hojas filtra directamente con openpyxl. HTML y EPUB requieren markitdown. CSV, TXT, MD y JSON usan UTF-8.
- Audio o video requiere ffmpeg, openai-whisper y --model "ruta local de confianza a base.pt" con --lang es por defecto. Nunca cargues pesos adjuntos sin verificar. Si faltan, explica qué falta. Para demostraciones revisa además fotogramas en cambios relevantes, por ejemplo ffmpeg -ss 00:01:20 -i "video.mp4" -frames:v 1 -n "captura.png". La transcripción solo cubre voz.
- Para ZIP inspecciona el índice, tamaño expandido y rutas antes de seleccionar archivos. Evita descomprimir todo o ejecutar contenido. Procesa miembros necesarios en directorio aislado.
- Comprueba el resultado y su cobertura. Si se pidió un entregable, copia solo la salida verificada a outputs. Evita reenviar el contenido completo en el chat.
