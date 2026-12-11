"""Carrossel 4:5 no padrão visual 056 (referências de design, 10/12/2026).
Capa e fecho em dourado com textura; miolo creme com textura. Serifada com itálico em destaque,
caixas de contorno fino, linha vertical com bolinha, faixa lateral "ARRASTE PARA O LADO" na capa,
assinatura espaçada no rodapé.
Uso: python3 carrossel_056.py roteiro.json pasta_saida
Linhas: [texto, estilo] com estilo t (título), ti (título itálico destaque), r (texto), ri (itálico destaque),
f (fonte, pequena), '' (espaço). Bloco "caixas": lista de textos em caixas."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent.parent / 'videos')); import estilo
W, H, X = 1080, 1350, 110
c = json.loads(Path(sys.argv[1]).read_text()); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
F = lambda n, t: ImageFont.truetype(str(estilo.FONTES / n), t)
CANVAS = Path('/mnt/skills/examples/canvas-design/canvas-fonts')
fs = {'t': F('PlayfairDisplay.ttf', 84), 'ti': F('PlayfairDisplay-Italic.ttf', 84), 'r': F('EBGaramond-Regular.ttf', 50),
      'ri': F('EBGaramond-Italic.ttf', 52), 'f': F('Poppins-Light.ttf', 28), 'cx': F('Poppins-Light.ttf', 32)}
fA, fA2 = ImageFont.truetype(str(CANVAS / 'InstrumentSans-Bold.ttf'), 24), ImageFont.truetype(str(CANVAS / 'InstrumentSans-Regular.ttf'), 24)
rng = np.random.default_rng(4)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def textura(esc, cla):
    t = np.clip((xx / W) * .55 + (1 - yy / H) * .45, 0, 1)[..., None]
    a = np.array(esc, np.float32) + (np.array(cla, np.float32) - np.array(esc, np.float32)) * t
    a += rng.normal(0, 4.5, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
TEMAS = {'ouro': ((118, 80, 45), (200, 160, 106), (252, 247, 238), (252, 247, 238)),
         'creme': ((236, 228, 214), (246, 241, 232), (44, 36, 30), (150, 102, 58))}
def esp(d, y, cor):
    s1, s2 = 'MENTE MULHER ', 'ESTOICA'
    w = sum(d.textlength(ch, font=fA) + 6 for ch in s1) + sum(d.textlength(ch, font=fA2) + 6 for ch in s2)
    x = (W - w) / 2
    for s, f in ((s1, fA), (s2, fA2)):
        for ch in s: d.text((x, y), ch, font=f, fill=cor); x += d.textlength(ch, font=f) + 6
n = len(c['laminas'])
for k, L in enumerate(c['laminas'], 1):
    esc, cla, tx, ac = TEMAS[L.get('tema', 'creme')]
    im = textura(esc, cla).convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    blocos = L['linhas']; caixas = L.get('caixas', [])
    alt = sum(int(fs[s].size * 1.22) if t else 30 for t, s in blocos) + (len(caixas) * 104 + 30 if caixas else 0)
    y = L.get('y', (H - alt) // 2 - 30)
    for t, s in blocos:
        if t:
            assert d.textlength(t, font=fs[s]) < W - 2 * X, t
            d.text((X, y), t, font=fs[s], fill=(ac if s in ('ti', 'ri') else tx) + ((175,) if s == 'f' else (255,)))
            y += int(fs[s].size * 1.22)
        else: y += 30
    if caixas:
        y += 20; y0 = y
        for t in caixas:
            assert d.textlength(t, font=fs['cx']) < W - 2 * X - 60, t
            d.rectangle((X + 20, y, W - X, y + 84), outline=tx + (200,), width=2)
            d.text((X + 46, y + 22), t, font=fs['cx'], fill=tx); y += 104
        d.line((X - 4, y0, X - 4, y - 20), fill=tx + (150,), width=2)
        d.ellipse((X - 14, y0 + 32, X + 6, y0 + 52), fill=ac + (255,))
    if L.get('arraste'):
        d.rectangle((W - 64, 0, W, H), fill=(252, 247, 238, 40)); d.line((W - 64, 0, W - 64, H), fill=tx + (160,), width=2)
        tl = Image.new('RGBA', (700, 40)); dl = ImageDraw.Draw(tl)
        x = 0
        for ch in 'ARRASTE PARA O LADO  ›': dl.text((x, 4), ch, font=fA2, fill=tx + (220,)); x += dl.textlength(ch, font=fA2) + 6
        tl = tl.rotate(90, expand=True); ov.alpha_composite(tl, (W - 52, H - 760))
    esp(d, H - 95, tx + (210,))
    d.text((W - X, H - 95), f'{k}/{n}', font=fA2, fill=tx + (170,), anchor='ra')
    Image.alpha_composite(im, ov).convert('RGB').save(out / f'{k:02d}.jpg', quality=95)
print('ok', n)
