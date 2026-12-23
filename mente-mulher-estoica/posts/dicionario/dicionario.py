"""Dicionário da Mulher Estoica: verbete em arte 1080x1920 (story; padrão) ou 1080x1350 (feed).
Uso: python3 dicionario.py verbete.json saida.png [feed]
JSON: {"palavra": "...", "classe": "(s.f.)", "definicao": ["linha", ...], "exemplo": ["linha", ...]}
Fundo preto, dourado, Playfair (palavra) e EB Garamond (texto)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = Path(__file__).resolve().parents[2] / 'videos/fontes'
v = json.loads(Path(sys.argv[1]).read_text())
FEED = len(sys.argv) > 3 and sys.argv[3] == 'feed'
W, H = (1080, 1350) if FEED else (1080, 1920)
OURO, BRANCO, CINZA = (201, 168, 106), (240, 236, 228), (150, 145, 138)
im = Image.new('RGB', (W, H), (12, 12, 12)); d = ImageDraw.Draw(im)
pf = ImageFont.truetype(str(F/'PlayfairDisplay.ttf'), 150)
cls = ImageFont.truetype(str(F/'EBGaramond-Italic.ttf'), 58)
txt = ImageFont.truetype(str(F/'EBGaramond-Regular.ttf'), 60)
ita = ImageFont.truetype(str(F/'EBGaramond-Italic.ttf'), 62)
rod = ImageFont.truetype(str(F/'EBGaramond-Italic.ttf'), 40)
rod2 = ImageFont.truetype(str(F/'EBGaramond-Medium.ttf'), 40)
X = 90; y = 230 if FEED else 520
rot = ImageFont.truetype(str(F/'EBGaramond-Italic.ttf'), 50)
d.text((X, y-110), 'Dicionário Estoico Contemporâneo', font=rot, fill=OURO)
d.rectangle((X, y-38, X+d.textlength('Dicionário Estoico Contemporâneo', font=rot), y-35), fill=OURO)
d.text((X, y), v['palavra'], font=pf, fill=BRANCO)
x2 = X + d.textlength(v['palavra'], font=pf) + 14
d.text((x2+40, y+10), '*', font=cls, fill=OURO)
d.ellipse((x2, y+128, x2+30, y+158), fill=OURO)
y += 200; d.text((X, y), v['classe'], font=cls, fill=CINZA)
y += 110; d.rectangle((X, y, X+170, y+8), fill=OURO)
y += 60
for l in v['definicao']:
    d.text((X, y), l, font=txt, fill=BRANCO); y += 76
y += 50
d.text((X, y), 'Exemplo:', font=cls, fill=CINZA); y += 80
for l in v['exemplo']:
    d.text((X, y), l, font=ita, fill=OURO); y += 78
y = H - (170 if FEED else 400); d.rectangle((X, y, X+170, y+8), fill=OURO)
d.text((X, y+40), '* Palavra inventada para nomear', font=rod, fill=CINZA)
d.text((X, y+90), 'o que a gente sente.', font=rod, fill=CINZA)
s = '@mente_mulher_estoica'; d.text((X, y+160), s, font=rod2, fill=BRANCO)
im.save(sys.argv[2]); print('ok', sys.argv[2])
