"""Optimiza capturas PNG estáticas sin cambiar sus píxeles. Requiere Pillow."""
import argparse
from pathlib import Path
from io import BytesIO
from PIL import Image

def preparar(origen,destino):
    data=Path(origen).read_bytes()
    with Image.open(BytesIO(data)) as img:
        if img.format!='PNG' or getattr(img,'is_animated',False):
            raise ValueError('Usa una captura PNG estática')
        buf=BytesIO()
        img.save(buf,format='PNG',optimize=True)
        trial=buf.getvalue()
        with Image.open(BytesIO(trial)) as check:
            if (len(trial)<len(data) and img.size==check.size and
                img.convert('RGBA').tobytes()==check.convert('RGBA').tobytes() and
                all(img.info.get(k)==check.info.get(k) for k in ('icc_profile','gamma','exif','srgb'))):
                data=trial
    with Path(destino).open('xb') as f:
        f.write(data)
    return len(data)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('original')
    ap.add_argument('salida')
    args=ap.parse_args()
    print(preparar(args.original,args.salida),'bytes')
