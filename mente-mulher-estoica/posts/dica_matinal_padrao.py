"""Story 'Dica matinal de hoje' no modelo do POST PADRÃO (pedido da Simone em 19/12/2026):
foto em círculo com aro dourado, nome e @ no alto; caixa com borda dourada fina com o selo
'Dica matinal de hoje', título, corpo, fecho em dourado e a fonte em itálico. 9:16.

    python3 dica_matinal_padrao.py foto_perfil.jpg ../videos/frases/matinais/AAAA-MM-DD.json saida.png
A foto nunca vai para o repositório. Mesmo JSON do dicas_matinais.py (titulo, corpo, fecho, credito).
"""
import sys, json
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)
W, H = 1080, 1920
FUNDO, CREME, BR, CZ, G = (12, 12, 12), (236, 230, 218), (222, 218, 210), (150, 146, 140), estilo.DOURADO

foto, c, saida = sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3]
im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)

# cabeçalho igual ao post padrão
D, cx, cy = 220, 210, 300
f = Image.open(foto).convert('RGB'); fw, fh = f.size; s = min(fw, fh)
f = f.crop(((fw - s) // 2, 0, (fw + s) // 2, s)).resize((D, D), Image.LANCZOS)
m = Image.new('L', (D * 4, D * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), 255); m = m.resize((D, D), Image.LANCZOS)
im.paste(f, (cx - D // 2, cy - D // 2), m)
d.ellipse((cx - D // 2 - 4, cy - D // 2 - 4, cx + D // 2 + 4, cy + D // 2 + 4), outline=G, width=3)
d.line((375, cy - 80, 375, cy + 80), fill=G, width=2)
d.text((415, cy - 14), 'Mente Mulher Estoica', font=ebg('Medium', 58), fill=CREME, anchor='ls')
d.text((415, cy + 50), '@mente_mulher_estoica', font=ebg('Regular', 34), fill=CZ, anchor='ls')

# caixa com borda dourada
bx0, by0, bx1, by1 = 58, 470, W - 58, 1770
d.rounded_rectangle((bx0, by0, bx1, by1), radius=34, outline=G, width=2)
X, lim = 130, bx1 - 130 - 50
fs, ft, fc, ff = ebg('Italic', 44), ebg('Medium', 72), ebg('Regular', 50), ebg('Medium', 58)
def linha(l, fnt):
    assert d.textlength(l, font=fnt) < lim, l
alt = 70 + len(c['titulo']) * 86 + 40 + sum(len(p) * 62 + 30 for p in c['corpo']) + 20 + len(c["fecho"]) * 70 + 110
y = by0 + max(70, (by1 - by0 - alt) // 2)
d.text((X, y), 'Dica matinal de hoje', font=fs, fill=G); y += 62
d.line((X, y, X + 140, y), fill=G, width=2); y += 40
for l in c['titulo']: linha(l, ft); d.text((X, y), l, font=ft, fill=CREME); y += 86
y += 30
for p in c['corpo']:
    for l in p: linha(l, fc); d.text((X, y), l, font=fc, fill=BR); y += 62
    y += 30
y += 10
for l in c['fecho']: linha(l, ff); d.text((X, y), l, font=ff, fill=G); y += 70
y += 30
if c.get('credito'):
    for l in ([c['credito']] if isinstance(c['credito'], str) else c['credito']):
        linha(l, ebg('Italic', 36)); d.text((X, y), l, font=ebg('Italic', 36), fill=CZ); y += 48
assert y < by1 - 30, y
im.save(saida); print('ok', saida, y)
