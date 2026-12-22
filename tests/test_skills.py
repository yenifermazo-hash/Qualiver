import runpy, unittest, tempfile, subprocess, sys, json
from pathlib import Path
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader

skills=Path(__file__).resolve().parents[1]/"skills"
ctx=skills/"optimizar-tokens/scripts"

class Skills(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)

    def test_contexto(self):
        init=runpy.run_path(str(ctx/"iniciar.py"))["iniciar"]
        with self.assertRaises(ValueError):init(self.root,"../otro")
        init(self.root,"Prueba")
        folder=self.root/"Prueba"
        base=folder/"CONTEXT.md"
        base.write_text("preservar")
        init(self.root,"Prueba")
        self.assertEqual(base.read_text(),"preservar")
        def call(*args):
            return json.loads(subprocess.check_output([sys.executable,str(ctx/"contexto.py"),str(folder),*args]))
        self.assertIsNone(call()["ventana"])
        for number,value in [(49,False),(50,True),(79,True),(80,False)]:
            self.assertEqual(call("--percent",str(number))["sugerir_compactar"],value)
        nota=self.root/"nota.md"
        nota.write_text("Revisar inventario")
        r=call("--save",str(nota),"--revision","nuevo","--percent","80")
        self.assertEqual(r["accion"],"sugerir chat nuevo")
        self.assertIn("inventario",(folder/"RETOMAR.md").read_text(encoding="utf8"))

    def test_captura(self):
        preparar=runpy.run_path(str(skills/"qualiver-documento-ajustes/scripts/captura.py"))["preparar"]
        a,b=self.root/"a.png",self.root/"b.png"
        Image.new("RGBA",(300,200),(50,61,90,100)).save(a,compress_level=0)
        self.assertLess(preparar(a,b),a.stat().st_size)
        with Image.open(a) as x, Image.open(b) as y:self.assertEqual(x.tobytes(),y.tobytes())
        with self.assertRaises(FileExistsError):preparar(a,b)

    def test_pdf(self):
        optimizar=runpy.run_path(str(skills/"codeai-qualiver/scripts/pdf_ligero.py"))["optimizar"]
        a,b=self.root/"a.pdf",self.root/"b.pdf"
        c=Canvas(str(a),pageCompression=0)
        for i in range(40):c.drawString(10,20+i*15,"Prueba de texto")
        c.save()
        optimizar(a,b)
        self.assertLess(b.stat().st_size,a.stat().st_size)
        self.assertEqual(PdfReader(a).pages[0].extract_text(),PdfReader(b).pages[0].extract_text())
