"""Uso: python pdf_ligero.py original.pdf copia.pdf (pypdf)."""
from pathlib import Path
from io import BytesIO
import argparse
from pypdf import PdfReader, PdfWriter

def optimizar(src, dst):
    data=Path(src).read_bytes()
    reader=PdfReader(BytesIO(data))
    if reader.is_encrypted or '/AcroForm' in reader.root_object or '/Perms' in reader.root_object or b'/ByteRange' in data:
        raise ValueError('Conservar el original protegido, firmado o interactivo')
    writer=PdfWriter(clone_from=reader)
    for page in writer.pages:
        page.compress_content_streams()
    buf=BytesIO()
    writer.write(buf)
    if buf.tell()>=len(data):
        return 'Original más pequeño o igual. Sin copia.'
    buf.seek(0)
    check=PdfReader(buf)
    if len(check.pages)!=len(reader.pages) or any(a.extract_text()!=b.extract_text() or list(a.mediabox)!=list(b.mediabox) for a,b in zip(reader.pages,check.pages)):
        raise ValueError('Diferencias en el contenido. Conservar original')
    with Path(dst).open('xb') as f:
        f.write(buf.getvalue())
    return f'{len(data)} -> {len(buf.getvalue())} bytes. Verificar visualmente.'

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('original')
    ap.add_argument('copia')
    a=ap.parse_args()
    print(optimizar(a.original,a.copia))
