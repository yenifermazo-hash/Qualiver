"""Genera una guía A4 de Qualiver desde JSON local. Python 3.10+, reportlab, Pillow."""
from pathlib import Path
from io import BytesIO
import argparse
import json
from reportlab.lib.colors import HexColor as color
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit, ImageReader
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from PIL import Image, ImageOps

assets=Path(__file__).resolve().parents[1]/"recursos"
W,H=A4
L=51
R=W-L
B=R-L
green="#00534f"
aqua="#489e97"
orange="#ff761c"
ink="#253938"
muted="#536967"
line="#c8dbd9"
light="#f2f7f6"
white="#ffffff"

def generate(source,output):
    source,output=Path(source),Path(output)
    d=json.loads(source.read_text(encoding="utf-8-sig"))
    pages=d["paginas"]
    if not pages or output.suffix.lower()!=".pdf":
        raise ValueError("Se requieren páginas y una salida PDF")
    for face,weight in (("r","Regular"),("s","SemiBold"),("b","Bold")):
        fm.registerFont(TTFont(face,str(assets/f"Montserrat-{weight}.ttf")))
    buf=BytesIO()
    c=Canvas(buf,pagesize=A4,pageCompression=1)
    c.setTitle(d["titulo"])
    c.setAuthor("Qualiver")
    kind=d.get("tipo","Manual de usuario")
    def box(x,y,w,h,col,r=0):
        c.setFillColor(color(col))
        c.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
    def grad(x,y,w,h,cols):
        c.saveState()
        p=c.beginPath()
        p.rect(x,H-y-h,w,h)
        c.clipPath(p,stroke=0)
        c.linearGradient(x,0,x+w,0,list(map(color,cols)))
        c.restoreState()
    def text(x,y,t,size=10,f="r",col=ink,align="left",width=B,spacing=0):
        t=str(t)
        tw=fm.stringWidth(t,f,size)+max(0,len(t)-1)*spacing
        if tw>width+.2:
            raise ValueError("Acorta este texto o divídelo en dos líneas: "+t[:55])
        x-=tw*{"left":0,"center":.5,"right":1}[align]
        obj=c.beginText(x,H-y)
        obj.setFont(f,size)
        obj.setFillColor(color(col))
        obj.setCharSpace(spacing)
        obj.textOut(t)
        c.drawText(obj)
    def center(y,t,size,f="b",col=green,spacing=0):
        text(W/2,y,t,size,f,col,"center",B,spacing)
    def para(x,y,t,w=B,size=10.2,f="r",col=ink,dy=15):
        for s in simpleSplit(t,f,size,w):
            text(x,y+size,s,size,f,col,width=w)
            y+=dy
        return y
    def logo(x,y,n):
        c.drawImage(str(assets/"logo.png"),x,H-y-n,n,n,mask="auto")
    def circle(x,y,r,col):
        c.setFillColor(color(col))
        c.circle(x,H-y,r,stroke=0,fill=1)
    def cards(y,items):
        if not 1<=len(items)<=3:raise ValueError("Usa entre una y tres tarjetas")
        w=(B-9*(len(items)-1))/len(items)
        h=35+13*max(len(simpleSplit(v,"r",9.4,w-20)) for k,v in items)
        for j,(k,v) in enumerate(items):
            x=L+j*(w+9)
            box(x,y,w,h,line,6)
            box(x+.7,y+.7,w-1.4,h-1.4,white,6)
            box(x+3,y,w-6,1.5,"#00a89e")
            text(x+10,y+17,k.upper(),7.2,"b",green,width=w-20,spacing=1)
            para(x+10,y+24,v,w-20,9.4,dy=13)
        return y+h+16
    grad(0,0,W,7,[green,aqua,orange])
    for x,y,r,col in [(W-55,66,87,light),(76,225,43,light),(34,677,96,"#fdf6f0")]:
        circle(x,y,r,col)
    logo(W/2-19,250,38)
    box(W/2-74,327,148,18,green,9)
    text(W/2,339,kind.upper(),7.1,"b",white,"center",137,1.9)
    center(359,d["aplicacion"],8.5,"r",muted)
    title=simpleSplit(d["titulo"],"b",30,460)
    if len(title)>3:raise ValueError("Acorta el título de portada")
    off=(len(title)-1)*17
    for j,s in enumerate(title):center(423-off+j*35,s,30)
    center(458+off,d["subtitulo"],14,"s","#008d88")
    grad(W/2-26,494+off,52,2,[orange,aqua])
    center(526+off,"DIRIGIDO A",7,"s",muted,1.5)
    center(549+off,d["publico"],15)
    if d.get("claves"):cards(704,d["claves"])
    grad(0,H-38,W,38,[green,aqua])
    center(H-16,d.get("pie_portada","QUALIVER · QUALIVER.COM.CO"),7.4,"r",white,1)
    c.showPage()
    index=[(block[1],n) for n,page in enumerate(pages,1) for block in page if block[0]=="titulo"]
    step=fig=0
    for n,blocks in enumerate(pages,1):
        if not blocks:raise ValueError("Página vacía")
        c.bookmarkPage(f"p{n}")
        logo(L,15,16)
        text(R,21,kind.upper(),6.5,"b",green,"right",B-30,1.5)
        for j,s in enumerate(("PREPARADO PARA: "+d["publico"],"FECHA: "+d["fecha"],"DE: Qualiver")):
            text(R,30+j*9,s,5.9,"s",muted,"right",B-30)
        grad(L,56,B,2.5,[green,aqua,orange])
        box(L,815,B,.7,line)
        text(L,826,"Qualiver",6,"b",green)
        text(L+32,826,"· "+kind+" · "+d["titulo"].replace("\n"," "),6,"r",muted,width=B-110)
        text(R,826,f"Página {n} de {len(pages)}",6,"r",muted,"right")
        y=83
        for key,*a in blocks:
            if key in ("titulo","indice"):
                box(L,y+3,3,15,orange)
                text(L+10,y+16,"Contenido" if key=="indice" else a[0],16,"b",green,width=B-10)
                box(L,y+24,B,1,line)
                y+=34
                if key=="indice":
                    for j,(label,num) in enumerate(index,1):
                        text(L,y+15,f"{j:02}",9,"b",orange)
                        text(L+23,y+15,label,10,"s",green,width=B-50)
                        text(R,y+15,num,10,"s",muted,"right")
                        c.linkAbsolute("",f"p{num}",(L,H-y-24,R,H-y))
                        box(L,y+24,B,.7,line)
                        y+=26
                    y+=13
            elif key=="texto":y=para(L,y,a[0])+11
            elif key=="tarjetas":y=cards(y,a[0])
            elif key=="paso":
                step+=1
                circle(L+11,y+11,11,orange)
                text(L+11,y+14.5,step,10,"b",white,"center",21)
                text(L+31,y+14,a[0],11,"b",green,width=B-31)
                y=para(L+31,y+22,a[1],B-31)+11
            elif key=="captura":
                path=(source.parent/a[0]).resolve()
                if not path.is_relative_to(source.resolve().parent):raise ValueError("Captura fuera de la carpeta del manual")
                with Image.open(path) as im:
                    img=ImageOps.exif_transpose(im)
                    k=min((B-36)/img.width,265/img.height,1)
                    w,h=img.width*k,img.height*k
                    c.drawImage(ImageReader(img), (W-w)/2,H-y-h,w,h,mask="auto")
                fig+=1
                y+=h
                center(y+14,f"Figura {fig}. "+a[1],8,"r",muted)
                y+=31
            elif key in ("nota","consejo"):
                col=green if key=="nota" else orange
                h=34+14*len(simpleSplit(a[1],"r",9.4,B-24))
                box(L,y,B,h,light if key=="nota" else "#fdf5ee",6)
                box(L,y,2,h,col)
                text(L+12,y+16,a[0].upper(),7.5,"b",col,width=B-24,spacing=1)
                para(L+12,y+23,a[1],B-24,9.4,dy=14)
                y+=h+15
            elif key=="tabla":
                for i,(u,v) in enumerate(a[0]):
                    columns=[(u,L+8,165),(v,L+190,B-199)]
                    f="b" if not i else "r"
                    h=14+13*max(len(simpleSplit(t,f,9,w)) for t,x,w in columns)
                    box(L,y,B,h,green if not i else (white if i%2 else light))
                    for t,x,w in columns:para(x,y+6,t,w,9,f,white if not i else ink,13)
                    box(L,y+h,B,.6,line)
                    y+=h
                y+=14
            elif key=="ejemplo":
                h=18+14*len(simpleSplit(a[0],"r",9.5,B-28))
                box(L,y,B,h,"#103330",6)
                y=para(L+14,y+9,a[0],B-28,9.5,"r",white,14)+23
            else:raise ValueError("Bloque desconocido: "+key)
            if y>813:raise ValueError(f"Página {n} demasiado larga en {key}. Mueve bloques a otra página.")
        c.showPage()
    c.save()
    with output.open("xb") as out:out.write(buf.getvalue())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("output")
    args=p.parse_args()
    generate(args.source,args.output)
