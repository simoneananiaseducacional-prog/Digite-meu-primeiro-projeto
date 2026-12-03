"""Story diário 'Dicas matinais' (9:16, PNG): preto, selo dourado no alto, título serifado, corpo em serifa,
fecho em dourado, @ e crédito no rodapé. Sem foto (a foto é do padrão de frases autorais, card_frase_reel.py).
Uso: python3 dicas_matinais.py frases/matinais/AAAA-MM-DD.json saida.png"""
import sys, json
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)   # Cormorant tem o circunflexo torto
from pathlib import Path
W, H, X = 1080, 1920, 90
CREME, BR, CZ, G = (245, 238, 226), (225, 222, 216), (150, 150, 150), estilo.DOURADO
c = json.loads(Path(sys.argv[1]).read_text())
im = Image.new('RGB', (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
fs, ft, fc, ff = ebg('Italic', 56), ebg('Medium', 86), ebg('Regular', 56), ebg('Medium', 70)
def largura(l, f): assert d.textlength(l, font=f) < W - 2 * X, l
# selo
d.text((W // 2, 250), 'Dicas matinais', font=fs, fill=G, anchor='mm')
d.line((W // 2 - 70, 300, W // 2 + 70, 300), fill=G, width=2)
# bloco centralizado na vertical
alt = len(c['titulo']) * 96 + 60 + sum(len(p) * 70 + 44 for p in c['corpo']) + 30 + len(c['fecho']) * 82
y = max(380, (H - alt) // 2 + 40)
for l in c['titulo']: largura(l, ft); d.text((X, y), l, font=ft, fill=CREME); y += 96
y += 60
for p in c['corpo']:
    for l in p: largura(l, fc); d.text((X, y), l, font=fc, fill=BR); y += 70
    y += 44
y += 30
for l in c['fecho']: largura(l, ff); d.text((X, y), l, font=ff, fill=G); y += 82
assert y < H - 300, y
d.text((X, H - 250), '@mente_mulher_estoica', font=ebg('Italic', 44), fill=BR)
if c.get('credito'): d.text((X, H - 190), c['credito'], font=ebg('Italic', 36), fill=CZ)
im.save(sys.argv[2]); print('ok', sys.argv[2])
