"""Reel "aula" no quadro branco: o ciclo do encanto (atenção intermitente, alerta, ansiedade que parece
conexão, apego) e o corte quando você para de alimentá-lo. Ideia do tema: carrossel de @unvellum; formato:
quadro branco (@intervalocriativo). Texto próprio. Base: reforço intermitente (Ferster e Skinner, 1957;
Dutton e Painter, 1993) e Epicteto, Manual, 5. Sem áudio. Uso: python3 aula_encanto.py saida.mp4 [t para prévia png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 29.0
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

C, R = (540, 1000), 330
CICLO = circulo(C, R, 3)
def no(ang, linhas, t0, cor=LAR, tam=46):
    x, y = C[0] + R * math.cos(ang), C[1] + R * math.sin(ang)
    return [escrito(x, y + (j - (len(linhas) - 1) / 2) * 54, l, mao(tam), cor, t0 + j * 0.6, 0.7) for j, l in enumerate(linhas)], (x, y, len(linhas))
NOS = [no(-math.pi / 2, ['às vezes atenção,', 'às vezes silêncio'], 2.6), no(0, ['o cérebro', 'fica em alerta'], 5.6),
       no(math.pi / 2, ['ansiedade', 'parece conexão'], 8.6), no(math.pi, ['apego e', 'obsessão'], 11.6)]
gancho = [escrito(W / 2, 190, 'Por que o encanto', pincel(78), TINTA, -1, 0.01), escrito(W / 2, 280, 'nunca mais volta?', pincel(78), TINTA, -1, 0.01)]
pedido = [escrito(W / 2, 160, 'Envie para alguém', pincel(70), TINTA, 24.6, 0.8), escrito(W / 2, 245, 'que precisa ver isso.', pincel(70), TINTA, 25.4, 0.8)]
meio = [escrito(C[0], C[1] - 30, 'Você para de', mao(42), VER, 15.4, 0.8), escrito(C[0], C[1] + 30, 'alimentar o ciclo', mao(42), VER, 16.2, 0.8)]
pedestal = [escrito(W / 2, 1500, 'e a pessoa desce do pedestal.', mao(52), VER, 19.0, 1.0)]
fecho = [escrito(W / 2, 1650, 'Não era amor.', pincel(66), AZUL, 21.4, 0.8), escrito(W / 2, 1725, 'Era o cérebro em alerta.', pincel(66), AZUL, 22.2, 0.9)]
fonte = escrito(W / 2, 1860, 'Epicteto, Manual, 5  ·  @mente_mulher_estoica', mao(32), CINZA, 25.8, 0.8)

def ponta_seta(d, ang, cor):
    x, y = C[0] + R * math.cos(ang), C[1] + R * math.sin(ang); tx, ty = -math.sin(ang), math.cos(ang)  # sentido horário
    nx, ny = math.cos(ang), math.sin(ang)
    d.polygon([(x + tx * 22, y + ty * 22), (x - tx * 14 + nx * 18, y - ty * 14 + ny * 18), (x - tx * 14 - nx * 18, y - ty * 14 - ny * 18)], fill=cor)
def corte(d, frac):
    if frac <= 0: return None
    a = -3 * math.pi / 4; x, y = C[0] + R * math.cos(a), C[1] + R * math.sin(a)
    p0, p1 = (x - 70, y + 70), (x + 70, y - 70); q = (p0[0] + (p1[0] - p0[0]) * frac, p0[1] + (p1[1] - p0[1]) * frac)
    d.line([p0, q], fill=VER, width=12); return q if frac < 1 else None

def quadro(t):
    im = Image.fromarray(FUNDO).convert('RGBA'); d = ImageDraw.Draw(im); pontas = []
    if t < 24.4:
        a = 1 - ap(t, 23.9, 0.5)
        for lay, x, y, _, _ in gancho:
            if a < 1: lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
            im.alpha_composite(lay, (x, y))
    for it in pedido: pontas.append(escrever(im, it, t))
    pontas.append(tracar(d, CICLO, ap(t, 0.0, 2.4), LAR, 9))
    if t > 2.4:
        for k in range(4): ponta_seta(d, -math.pi / 4 + k * math.pi / 2, LAR)
    for itens, (x, y, n) in NOS:
        if t >= itens[0][3]:
            larg = max(it[0].width for it in itens) + 10; alt = n * 54 + 16
            d.rectangle((x - larg / 2, y - alt / 2, x + larg / 2, y + alt / 2), fill=(251, 251, 251))
        for it in itens: pontas.append(escrever(im, it, t))
    pontas.append(corte(d, ap(t, 14.6, 0.6)))
    for it in meio + pedestal + fecho: pontas.append(escrever(im, it, t))
    pontas.append(escrever(im, fonte, t))
    for p in pontas:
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
