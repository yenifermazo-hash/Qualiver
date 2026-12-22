# 02 · Ramas y pull requests

## El recorrido de un cambio

```
rama nueva  →  cambios  →  se prueba en el localhost  →  pull request  →  Camilo aprueba y une a main
```

1. **Rama nueva** desde `main`, con el formato `tipo/descripcion-corta`:
   - `feat/` funcionalidad nueva · `fix/` corrección · `db/` migración · `docs/` documentación
2. **Commits** en español, en imperativo, con prefijo: `feat: agrega inicio de sesión`.
3. Genera y ejecuta pruebas automatizadas cuando sea posible. Si no se ejecutaron, indica qué falta y cómo comprobarlo localmente.
4. **Pull request** hacia `main`, llenando la plantilla del repositorio si existe.
5. **Solo Camilo** revisa, aprueba y une. Si pide cambios, se hacen en la misma rama y el pull request se actualiza solo.
6. Una rama vive dos o tres días como máximo. Si crece más, se parte.

## Ver un cambio en el localhost (Windows)

Primera vez:

```bash
git clone -b <rama> <url-del-repositorio>
cd <carpeta>
npm install
npm run dev -- -p 4321
```

Las siguientes veces:

```bash
cd <carpeta>
git pull
npm run dev -- -p 4321
```

Abrir en el navegador `localhost:4321`. Para apagar: `Ctrl + C` en la terminal.

**Errores comunes:**
- `not a git repository`: la terminal no está dentro de la carpeta del proyecto. Primero `cd <carpeta>`.
- Página "404 Not Found" sencilla: ese puerto lo usa otro programa. Cambiar el número del puerto.
- `EADDRINUSE`: el puerto está ocupado. Cambiar el número del puerto.

## Migraciones de base de datos en un pull request

- La migración va en el mismo pull request que el código que la usa.
- Se aplica primero en `staging`.
- El pull request dice en su descripción qué migración trae y si ya se aplicó en `staging`.
- A `production` se lleva solo después de que Camilo une el pull request.


Un commit por intención. Usa también test/ y refactor/ para pruebas y simplificación. Ejemplo de rama fix/evitar-factura-duplicada y mensaje «fix: evita registrar dos veces la misma factura». Para cambios de datos documenta respaldo, restauración, responsable y condición para revertir. No crees respaldos productivos sin autorización.
