"""Crea la estructura local de AI-Context sin reemplazar archivos."""
import argparse
from pathlib import Path

def iniciar(base, nombre):
    if not nombre or nombre.strip()!=nombre or nombre in {".",".."} or any(c in nombre for c in '/\\:*?"<>|') or nombre.endswith("."):
        raise ValueError("Usa un nombre simple de proyecto")
    base=Path(base).expanduser().resolve()
    project=base/nombre
    if project.is_symlink() or project.resolve().parent!=base:
        raise ValueError("Carpeta fuera de la raíz")
    project.mkdir(parents=True,exist_ok=True)
    archivos={
      base/"_global.md":"# Preferencias generales\nIdioma, forma de trabajo y restricciones comunes. Sin datos de clientes.",
      base/"_skills.md":"# Herramientas y skills disponibles\nAnota qué herramienta puede acceder a qué archivos.",
      base/"_ajustes.md":"# Ajustes locales\nRutas y preferencias. No incluyas claves.",
      base/"_prompts-guia.md":"# Inicio\nLee CONTEXT.md y RETOMAR.md del proyecto activo. Confirma objetivo y próximo paso.\n\n# Cierre\nResume decisiones y pendientes. Entrega un mensaje para cambiar de IA.",
      base/"_plantilla-proyecto.md":"# Proyecto\n## Organización ficticia para ejemplos\nEmpresa de prueba\n## Objetivo\n## Alcance\n## Decisiones\n## Pendientes",
      project/"CONTEXT.md":f"# {nombre}\n## Objetivo\n## Proceso y restricciones\n## Archivos y PRD\n## Decisiones\n## Estado y siguiente paso",
      project/"_db.md":"# Datos\n## Pruebas independientes con datos ficticios\n## Producción\n## Tablas, relaciones y responsables\nSin claves ni cadenas de conexión.",
      project/"HISTORIAL.md":"# Hitos\nFecha, decisión y motivo.",
    }
    for sub in ("docs","referencias"):
        (project/sub).mkdir(exist_ok=True)
    for p,text in archivos.items():
        try:
            with p.open("x",encoding="utf-8") as f:
                f.write(text+"\n")
        except FileExistsError:
            continue
        print("Creado",p.name)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("raiz",type=Path)
    parser.add_argument("nombre")
    args=parser.parse_args()
    iniciar(args.raiz,args.nombre)
