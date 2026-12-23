"""Reel "aula" no quadro branco: a dicotomia do controle desenhada aos poucos, em canetas coloridas,
como professora explicando. Ideia do formato: vídeo de desenho da @intervalocriativo (mentora explicando controle).
Texto próprio. Fonte: Epicteto, Manual (Encheirídion), 1.
Sem áudio (a música é escolhida no Instagram). Uso: python3 aula_controle.py saida.mp4 [t para prévia png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 28.0
FT = Path(__file__).with_name('fontes')
def mao(t): return ImageFont.truetype(str(FT / 'GochiHand-Regular.ttf'), t)
def pincel(t): return ImageFont.truetype(str(FT / 'CaveatBrush-Regular.ttf'), t)
TINTA, LAR, VER, AZUL, CINZA = (32, 32, 38), (236, 112, 36), (34, 150, 86), (36, 104, 214), (120, 120, 126)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.8): return cl((t - t0) / d)

rng = np.random.default_rng(5)
FUNDO = np.clip(np.full((H, W, 3), 251, np.float32) + rng.normal(0, 1.6, (H, W, 1)), 0, 255).astype(np.uint8)

def camada(s, f, cor):
    w = int(f.getlength(s)) + 24; h = int(f.size * 1.6)
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((12, h / 2), s, font=f, fill=cor + (255,), anchor='lm')
    return lay
def escrito(cx, cy, s, f, cor, t0, d=0.8):
    lay = camada(s, f, cor); return (lay, int(cx - lay.width / 2), int(cy - lay.height / 2), t0, d)
def escrever(base, item, t):
    lay, x, y, t0, d = item; p = ap(t, t0, d)
    if p <= 0: return None
    w = max(1, int(lay.width * p)); base.alpha_composite(lay.crop((0, 0, w, lay.height)), (x, y))
    return (x + w, y + lay.height // 2) if p < 1 else None   # ponta da caneta

def circulo(c, r, semente):
    g = np.random.default_rng(semente); n = 220; fase = g.uniform(0, 6.28)
    pts = []
    for i in range(n + 8):          # passa um pouco do início, como traço feito à mão
        a = -math.pi / 2 + 2 * math.pi * i / n
        rr = r * (1 + 0.012 * math.sin(3 * a + fase) + 0.008 * math.sin(7 * a))
        pts.append((c[0] + rr * math.cos(a), c[1] + rr * math.sin(a)))
    return pts
def tracar(d, pts, frac, cor, larg):
    k = int(len(pts) * frac)
    if k >= 2: d.line(pts[:k], fill=cor, width=larg, joint='curve')
    return pts[k - 1] if 0 < frac < 1 and k >= 1 else None

C = (540, 1060)
GRANDE, PEQ = circulo(C, 430, 1), circulo(C, 255, 2)
gancho = [escrito(W / 2, 190, 'Por que você se cansa tanto?', pincel(78), TINTA, -1, 0.01)]
pedido = [escrito(W / 2, 160, 'Salve para lembrar', pincel(70), TINTA, 22.6, 0.8),
          escrito(W / 2, 245, 'quando a cabeça pesar.', pincel(70), TINTA, 23.4, 0.8)]
rot_g = escrito(C[0], C[1] - 472, 'Não depende de você', mao(50), LAR, 2.6, 1.0)
rot_p = escrito(C[0], C[1] - 185, 'Depende de você', mao(52), VER, 5.4, 1.0)
fora = []
for i, ((x, y), ls) in enumerate([((205, 400), ['a opinião', 'dos outros']), ((880, 400), ['o passado']),
                                  ((205, 1600), ['o trânsito']), ((875, 1600), ['o resultado'])]):
    for j, l in enumerate(ls): fora.append(escrito(x, y + j * 56, l, mao(50), LAR, 7.0 + i * 1.5 + j * 0.5, 0.7))
dentro = [escrito(C[0], C[1] - 92 + i * 60, s, mao(46), VER, 13.0 + i * 1.5, 0.8)
          for i, s in enumerate(['suas escolhas', 'suas palavras', 'seu esforço', 'como você responde'])]
fecho = [escrito(W / 2, 1720, 'Cansaço é pôr energia', pincel(64), AZUL, 20.2, 0.9),
         escrito(W / 2, 1790, 'onde você não manda.', pincel(64), AZUL, 21.0, 0.9)]
fonte = escrito(W / 2, 1860, 'Epicteto, Manual, 1  ·  @mente_mulher_estoica', mao(32), CINZA, 23.8, 0.8)

def seta(d, frac):
    if frac <= 0: return None
    y0, y1 = 1668, C[1] + 268; y = y0 + (y1 - y0) * frac
    d.line([(C[0], y0), (C[0], y)], fill=AZUL, width=7)
    if frac >= 1: d.polygon([(C[0], y1 - 8), (C[0] - 20, y1 + 26), (C[0] + 20, y1 + 26)], fill=AZUL)
    return (C[0], y) if frac < 1 else None

def quadro(t):
    im = Image.fromarray(FUNDO).convert('RGBA'); d = ImageDraw.Draw(im); pontas = []
    if t < 22.4:
        a = 1 - ap(t, 21.9, 0.5)
        lay, x, y, _, _ = gancho[0]
        if a < 1: lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        im.alpha_composite(lay, (x, y))
    for it in pedido: pontas.append(escrever(im, it, t))
    pontas.append(tracar(d, GRANDE, ap(t, 0.0, 2.4), LAR, 9))
    pontas.append(escrever(im, rot_g, t))
    pontas.append(tracar(d, PEQ, ap(t, 3.8, 1.5), VER, 9))
    pontas.append(escrever(im, rot_p, t))
    if t > 6.6: d.line([(C[0] - 150, C[1] - 152), (C[0] - 150 + 300 * ap(t, 6.6, 0.5), C[1] - 152)], fill=VER, width=4)
    for it in fora + dentro + fecho: pontas.append(escrever(im, it, t))
    pontas.append(seta(d, ap(t, 19.0, 1.0)))
    pontas.append(escrever(im, fonte, t))
    for p in pontas:               # ponta da caneta: mostra movimento desde o quadro zero
        if p: d.ellipse((p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9), fill=(60, 60, 70))
    fade = cl((T - t) / 0.5)
    return (np.asarray(im.convert('RGB'), np.float32) * fade).astype(np.uint8)

saida = Path(sys.argv[1])
if len(sys.argv) > 2:
    for s in sys.argv[2].split(','):
        Image.fromarray(quadro(float(s))).save(saida.with_name(f'previa_{s}.png'))
    sys.exit()
ff = midia.gravador(saida, estatico=False)
for k in range(int(T * FPS)): ff.stdin.write(quadro(k / FPS).tobytes())
ff.stdin.close(); ff.wait(); print('ok', saida)
