"""Inspect a project or atomically save a short, user-visible handoff."""
import argparse, json, tempfile, time, hashlib, os
from datetime import datetime
from pathlib import Path

def revision(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16] if p.exists() else "nuevo"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("project",type=Path)
    ap.add_argument("--init", action="store_true", help="Crea un contexto nuevo sin reemplazar archivos")
    ap.add_argument("--save",type=Path)
    ap.add_argument("--revision")
    ap.add_argument("--percent",type=int,choices=range(101),metavar="0-100")
    a=ap.parse_args()
    if a.init:
        if a.save or a.revision or a.project.is_symlink():
            ap.error("Inicializa por separado en una ruta local directa")
        folder=a.project.expanduser()
        if folder.is_symlink(): ap.error("Evita enlaces")
        folder.mkdir(parents=True, exist_ok=True)
        if (folder/"RETOMAR.md").exists(): ap.error("Revisa primero el resumen existente")
        try:
            with (folder/"CONTEXT.md").open("x",encoding="utf8") as f:
                f.write(f"# {folder.name}\n\n## Objetivo y resultado esperado\n\n## Restricciones\n\n## Archivos clave\n\n## Estado verificado\n\n## Decisiones y motivos\n\n## Pendientes y siguiente paso\n")
        except FileExistsError:
            ap.error("Ya existe CONTEXT.md. Usa la consulta sin --init.")
        a.project=folder
    root=a.project.resolve(strict=True)
    base=root/"CONTEXT.md"
    out=root/"RETOMAR.md"
    if not base.is_file() or out.is_symlink() or base.is_symlink(): ap.error("Verifica el proyecto y su CONTEXT.md local")
    tag="# Retomar · optimizar-tokens"
    if a.save:
        body=a.save.read_text(encoding="utf-8-sig").strip()
        if not body or len(body)>1800 or len(body.splitlines())>15: ap.error("Usa de 1 a 15 líneas y hasta 1800 caracteres")
        if out.exists() and not out.read_text(encoding="utf8").startswith(tag+"\n"):
            ap.error("RETOMAR.md ajeno. Se conserva intacto.")
        with tempfile.NamedTemporaryFile(mode="w",encoding="utf8",dir=root,delete=False) as f:
            f.write(tag+"\n"+datetime.now().astimezone().isoformat(timespec="minutes")+"\n\n"+body+"\n")
        tmp=Path(f.name)
        try:
            if revision(out)!=a.revision: ap.error("Cambió el resumen. Relee antes de integrar.")
            os.replace(tmp,out)
        finally:
            tmp.unlink(missing_ok=True)
    age=(time.time()-(out if out.exists() else base).stat().st_mtime)/3600
    print(json.dumps(dict(revision=revision(out),horas=round(age,1),revisar_avances=age>=24,
          viernes=datetime.now().weekday()==4, hay_resumen=out.exists(),
          base_mas_reciente=out.exists() and base.stat().st_mtime>out.stat().st_mtime,
          revisar_base=(time.time()-base.stat().st_mtime)>=7*86400,
          sugerir_compactar=a.percent is not None and 50<=a.percent<80, ventana=a.percent,accion="desconocida" if a.percent is None else
          "sugerir chat nuevo" if a.percent>=80 else "guardar avance" if a.percent>=50 else "continuar")))
if __name__=="__main__": main()
