"""
Genera el PDF del documento de ajustes Qualiver a partir del HTML.

Uso:
    python generar_pdf.py ruta/ajustes.html
    python generar_pdf.py ruta/ajustes.html --nombre "Ajustes a <aplicación> - <fechas>"

Intenta primero con Playwright (pip install playwright && playwright install chromium).
Si no está, usa Chrome o Edge instalados en el computador.
"""
import argparse
import re
import os
import shutil
import subprocess
import sys
from pathlib import Path


def con_playwright(html: Path, pdf: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        pagina = navegador.new_page()
        pagina.goto(html.resolve().as_uri())
        pagina.wait_for_load_state("networkidle")
        pagina.pdf(path=str(pdf), format="Letter", print_background=True,
                   prefer_css_page_size=True,
                   margin={"top": "16mm", "bottom": "16mm", "left": "15mm", "right": "15mm"})
        navegador.close()
    return True


def buscar_navegador():
    candidatos = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in candidatos:
        if os.path.exists(c):
            return c
    for nombre in ("google-chrome", "chromium", "chromium-browser", "msedge", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    return None


def con_chrome(html: Path, pdf: Path) -> bool:
    navegador = buscar_navegador()
    if not navegador:
        return False
    subprocess.run([
        navegador, f"--user-data-dir={pdf.parent / 'perfil'}", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
        f"--print-to-pdf={pdf.resolve()}", html.resolve().as_uri(),
    ], check=True)
    return pdf.exists()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("html")
    parser.add_argument("--nombre", help="Nombre del PDF sin la extensión")
    args = parser.parse_args()

    html = Path(args.html)
    if not html.exists():
        sys.exit(f"No encuentro el archivo: {html}")

    texto = html.read_text(encoding="utf-8")
    if "{{" in re.sub(r"<!--.*?-->", "", texto, flags=re.S):
        sys.exit("Completa los campos pendientes antes de generar el PDF.")

    nombre = args.nombre or html.stem
    if Path(nombre).name != nombre or not nombre:
        sys.exit("Nombre de salida inválido")
    pdf = html.with_name(f"{nombre}.pdf")

    if pdf.exists():
        sys.exit("Ya existe el PDF. Usa otro nombre.")
    import tempfile
    with tempfile.TemporaryDirectory(dir=html.parent) as tmp:
        prueba=Path(tmp)/"salida.pdf"
        try:
            ok=con_playwright(html, prueba)
        except Exception as exc:
            print("Playwright no disponible:",type(exc).__name__)
            ok=False
        if not ok:
            ok=con_chrome(html,prueba)
        if not ok or not prueba.is_file() or not prueba.read_bytes().startswith(b"%PDF-"):
            sys.exit("No fue posible generar el PDF. Verifica el navegador.")
        with pdf.open("xb") as f:
            f.write(prueba.read_bytes())
        print(f"PDF listo: {pdf.resolve()}")


if __name__ == "__main__":
    main()
