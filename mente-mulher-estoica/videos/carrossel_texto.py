"""Carrossel de texto 4:5 (preto e dourado, EB Garamond), um PNG por slide, conteúdo em JSON.
Estilos: selo, titulo, titulo_g, b, g, fonte, esp (linha vazia). Texto centralizado na vertical, @ no rodapé.
Uso: python3 carrossel_texto.py frases/carrosseis/x.json pasta_saida prefixo"""
import sys, json
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, X = 1080, 1350, 90
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)
G = estilo.DOURADO
EST = {'selo': (ebg('Italic', 40), G, 60), 'titulo': (ebg('Medium', 96), (245, 238, 226), 104),
       'titulo_g': (ebg('Italic', 92), G, 100), 'b': (ebg('Regular', 50), (228, 225, 219), 64),
       'g': (ebg('Italic', 52), G, 66), 'fonte': (ebg('Italic', 34), (150, 150, 150), 50), 'esp': (None, None, 34)}
c = json.loads(Path(sys.argv[1]).read_text()); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for n, sl in enumerate(c['slides'], 1):
    im = Image.new('RGB', (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    alt = sum(EST[s][2] for _, s in sl); y = (H - 120 - alt) // 2
    assert y > 70, (n, y)
    for t, s in sl:
        f, cor, p = EST[s]
        if f: assert d.textlength(t, font=f) < W - 2 * X, t; d.text((X, y), t, font=f, fill=cor)
        y += p
    d.text((X, H - 100), '@mente_mulher_estoica', font=ebg('Italic', 38), fill=(200, 200, 200))
    d.text((W - X, H - 100), f'{n}/{len(c["slides"])}', font=ebg('Italic', 34), fill=(120, 120, 120), anchor='ra')
    im.save(out / f'{sys.argv[3]}_{n}.png')
print('ok', out)
