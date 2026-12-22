"""Local extraction. Never print document contents."""
import argparse, json, os, shutil, subprocess, tempfile, sys
from pathlib import Path

def ocr(img):
    from PIL import ImageOps
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((4000,4000))
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp)/"ocr.png"
        img.save(p)
        if os.name == "nt":
            cmd = ["powershell.exe","-NoProfile","-File",str(Path(__file__).with_name("ocr.ps1")),str(p)]
        else:
            cmd = ["tesseract",str(p),"stdout","-l","spa+eng"]
        r = subprocess.run(cmd,capture_output=True,timeout=120)
        if r.returncode:
            raise RuntimeError(r.stderr.decode(errors="replace")[:300])
        return r.stdout.decode("utf8").strip()

def extract(a):
    from PIL import Image, ImageOps
    p=a.file.resolve(strict=True)
    ext=p.suffix.lower()
    meta={"archivo":p.name,"bytes":p.stat().st_size}
    parts=[]
    missing=[]
    if ext==".pdf":
        import pypdfium2 as pdf
        doc=pdf.PdfDocument(p)
        meta["paginas"]=len(doc)
        if a.info: return meta
        start,_,end=(a.pages or f"1-{len(doc)}").partition("-")
        start,end=int(start),int(end or start)
        if not 1<=start<=end<=len(doc): raise ValueError("Rango fuera del PDF")
        for n in range(start,end+1):
            page=doc[n-1]
            text=page.get_textpage().get_text_range().strip()
            if a.ocr or len(text)<50:
                try:
                    scan=ocr(page.render(scale=min(3,4000/max(page.get_size()))).to_pil())
                    if scan and scan.casefold()!=text.casefold():
                        text+= "\n\n[OCR]\n"+scan
                    if not scan: missing.append(n)
                except Exception as exc:
                    if not missing: meta["aviso"]=str(exc)[:320]
                    missing.append(n)
            parts.append(f"## Página {n}\n\n{text.strip()}")
            page.close()
        doc.close()
    elif ext in (".jpg",".jpeg",".png",".webp",".tiff",".tif",".bmp",".gif"):
        im=Image.open(p)
        meta.update(pixeles=im.size,cuadros=im.n_frames if hasattr(im,"n_frames") else 1)
        if a.info: return meta
        if a.preview:
            im=ImageOps.exif_transpose(im).convert("RGBA")
            im.thumbnail((1200,1200))
            bg=Image.new("RGB",im.size,"white")
            bg.paste(im,mask=im.getchannel("A"))
            out=create(a,".vista.jpg")
            with out.open("xb") as f: bg.save(f,"JPEG",quality=82,optimize=True)
            return dict(meta,salida=str(out),bytes_vista=out.stat().st_size)
        parts=[ocr(im)]
        if meta["cuadros"]>1: meta["aviso"]="Solo primer cuadro"
    elif a.info: return meta
    elif ext==".docx":
        import docx
        d=docx.Document(p)
        parts=[x.text for x in d.paragraphs]+[" | ".join(c.text for c in r.cells) for t in d.tables for r in t.rows]
    elif ext==".xlsx":
        import openpyxl
        book=openpyxl.load_workbook(p,read_only=True,data_only=False)
        for sheet in book:
            parts.append("## "+sheet.title)
            for i,row in enumerate(sheet.values,1):
                if any(x is not None for x in row):
                    parts.append(str(i)+" | "+" | ".join("" if x is None else str(x) for x in row))
        book.close()
    elif ext==".pptx":
        from pptx import Presentation
        for i,s in enumerate(Presentation(p).slides,1):
            parts.append(f"## Diapositiva {i}")
            parts.extend(x.text for x in s.shapes if x.has_text_frame)
    elif ext in (".md",".txt",".csv",".json"):
        parts=[p.read_text(encoding="utf-8-sig")]
    elif ext in (".mp3",".wav",".m4a",".ogg",".flac",".mp4",".mov",".avi",".webm",".mkv"):
        if not a.model or not shutil.which("ffmpeg"):
            raise ValueError("Requiere ffmpeg y --model con ruta local a pesos Whisper .pt de confianza")
        import whisper
        model=whisper.load_model(str(a.model.resolve(strict=True)),device="cpu")
        for seg in model.transcribe(str(p),language=a.lang,fp16=False,verbose=None)["segments"]:
            t=int(seg["start"])
            parts.append(f"[{t//60:02}:{t%60:02}] {seg['text'].strip()}")
    elif ext in (".html",".htm",".epub"):
        from markitdown import MarkItDown
        parts=[MarkItDown(enable_plugins=False).convert_local(str(p)).text_content]
    else: raise ValueError("Formato no admitido")
    text="\n\n".join(x for x in parts if x.strip()).strip()
    if not text: raise ValueError("Sin texto recuperado. Revisa el original.")
    out=create(a,".md")
    with out.open("x",encoding="utf8") as f: f.write(text+"\n")
    return dict(meta,salida=str(out),caracteres=len(text),revisar_paginas=missing)

def create(a,suffix):
    a.out.mkdir(parents=True,exist_ok=True)
    return a.out/(a.file.name+suffix)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("file",type=Path)
    ap.add_argument("--out",type=Path,default=Path("work/extractos"))
    ap.add_argument("--pages")
    ap.add_argument("--model",type=Path)
    ap.add_argument("--lang",default="es")
    ap.add_argument("--info",action="store_true")
    ap.add_argument("--preview",action="store_true")
    ap.add_argument("--ocr",action="store_true")
    a=ap.parse_args()
    if a.pages and a.file.suffix.lower()!=".pdf": ap.error("--pages solo para PDF")
    result=extract(a)
    print(json.dumps(result,ensure_ascii=False))
    if result.get("revisar_paginas"): sys.exit(2)
