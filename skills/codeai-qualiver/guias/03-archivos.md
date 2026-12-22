# Cargas y rendimiento

Define por tipo límites de bytes, dimensiones, píxeles y formatos. Mide el peso antes y después. Rechaza excedentes con una explicación. Valida otra vez en el servidor mediante decodificación real, permisos y cuotas. El MIME y la extensión no bastan. Usa nombres generados por el servidor.

Para fotos estáticas integra [la función web](../scripts/imagen.mjs) antes de construir FormData. Pasa el archivo devuelto y su nombre actualizado. Configura maxSide y maxBytes según el caso y activa foto solo para fotos que admitan compresión con pérdida. Usa WebP o AVIF si el navegador lo codifica y el destino lo acepta. Por defecto conserva los bytes originales. Excluye animaciones, firmas, documentos probatorios y texto pequeño. Para capturas usa PNG sin pérdida. Sirve tamaños responsivos con srcset y sizes, dimensiones explícitas y carga diferida fuera de la primera pantalla.

Para PDF conserva el original. Ejecuta [el compresor](../scripts/pdf_ligero.py) con Python y pypdf en un proceso aislado con límites de memoria y tiempo tras validar el archivo. Solo entrega la copia si es menor, conserva páginas y texto, y supera revisión visual. Excluye formularios, firmas, cifrados y documentos que deban permanecer idénticos.

Prueba un archivo pequeño, una foto grande, orientación, tipo falso, archivo dañado, exceso de tamaño y cancelación. Comprueba el resultado en servidor y móvil.
