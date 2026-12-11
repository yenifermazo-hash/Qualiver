# Organización y publicación

## Organización (Regla Qualiver)

- Páginas organizadas **por secciones**, con nombres claros (ej. Comercial, Financiera, Producción, Tiempos).
- **Uniformidad de diseño** en todas las páginas (ver `diseno-visual.md`).
- Páginas de trabajo o de prueba ocultas o eliminadas antes de entregar (confirma con el usuario antes de eliminar).

## Permisos

Desde el botón **Compartir** del informe:

| Rol | A quién | Puede |
|---|---|---|
| Editor | Equipo de Qualiver que mantiene el tablero, y quien el cliente indique | Modificar el informe |
| Lector | Usuarios del cliente que solo consultan | Ver y filtrar |

- Confirma con el usuario la lista de correos y el rol de cada uno. No compartas sin esa confirmación.
- Revisa también los permisos de las **fuentes de datos** en Looker Studio y de los **Google Sheets** de origen. Verifica con qué credenciales se consultan los datos: si la fuente usa las credenciales del propietario, los lectores no necesitan acceso al Sheets; si usa las del lector, cada lector necesita acceso. Confirma con el usuario cuál aplica.

## Compartir por enlace

- En **Compartir > Administrar acceso**, define si el enlace es restringido (solo personas agregadas), para cualquiera de la organización o para cualquiera con el enlace.
- Confirma con el usuario el nivel de acceso antes de activarlo; los datos de clientes no deben quedar públicos sin aprobación.

## Envíos automáticos

- **Compartir > Programar envío de correo**: destinatarios, páginas incluidas, frecuencia y hora.
- Los tableros diarios suelen distribuirse así; confirma hora y destinatarios con el usuario.
- Haz un envío de prueba y revisa que el PDF/correo muestre los datos esperados.

## Descarga en PDF

- **Archivo > Descargar > PDF**: elegir páginas y si se incluye el enlace al informe.
- Revisa que el contenido no se corte (sobre todo si el lienzo es muy alto o hay tablas largas).

## Inserción en otros espacios

- Para insertar el informe (ej. en Google Sites u otra página compatible), primero activa la inserción en **Archivo > Insertar informe**, y copia el código o la URL de inserción.
- Los permisos siguen aplicando: quien vea la página necesita acceso al informe según la configuración de compartir.

## Validación en modo de visualización

Antes de entregar, revisa el informe como lo verá el cliente (botón **Ver**):

- [ ] Todas las páginas cargan sin errores ni gráficos vacíos inesperados.
- [ ] Filtros probados según `filtros.md`.
- [ ] Navegación entre páginas funciona.
- [ ] El tamaño se ve bien en el dispositivo real (TV, tableta, celular, computador).
- [ ] Un usuario con rol de lector puede abrirlo (si es posible, prueba con una cuenta lectora).
