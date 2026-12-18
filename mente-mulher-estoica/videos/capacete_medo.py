"""Reel: capacete amarelo desfocado no escuro, chuva em bokeh, frase de Sêneca sobre o medo.
Sem foto de ninguém (capacete desenhado e desfocado). Sem áudio: a música entra no Instagram.
Frase: Sêneca, Cartas a Lucílio, 13.4. Segunda frase: texto autoral.
Uso: python3 capacete_medo.py saida.mp4 [t1,t2,...]
"""
import sys, math, random, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 13.0
FON = Path('/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes')
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
B, G, C = (240, 236, 228), estilo.DOURADO, (150, 146, 140)


def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.6): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1): return ap(t, t0) * (1 - ap(t, t1 - 0.5, 0.5))


def capacete():
    """Capacete genérico em 3/4: casco arredondado com luz, faixas, viseira curva. Desfocado depois."""
    S = 1000
    y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    cx, cy, rx, ry = 500, 470, 400, 380
    nx, ny = (x - cx) / rx, (y - cy) / ry
    casco = (nx ** 2 + ny ** 2) <= 1
    base = y < (cy + 300 - 0.25 * (x - cx))              # corte inclinado embaixo
    queixo = ((x - 560) / 330) ** 2 + ((y - 760) / 140) ** 2 <= 1
    forma = (casco & base) | (queixo & (y > 650))
    nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1))   # volume esférico
    luz = np.clip(0.35 + 0.75 * (nz * 0.7 - nx * 0.25 - ny * 0.35), 0, 1.25)
    cor = np.zeros((S, S, 3), np.float32) + np.array([236, 196, 30], np.float32)
    # faixas verde e azul seguindo a curva do casco
    curva = cy + 40 + 120 * nx ** 2
    cor[(y > curva) & (y < curva + 55)] = (24, 120, 64)
    cor[(y >= curva + 55) & (y < curva + 85)] = (28, 58, 140)
    # viseira escura, curva, deslocada para a frente (direita)
    vis = (y > curva + 105) & (y < curva + 250 - 60 * nx) & (x > 330)
    cor[vis] = (14, 16, 22)
    img = np.clip(cor * luz[..., None], 0, 255)
    brilho = np.exp(-(((x - 380) / 120) ** 2 + ((y - 300) / 70) ** 2)) * 120   # reflexo no topo
    img = np.clip(img + brilho[..., None], 0, 255)
    rgba = np.dstack([img, forma.astype(np.float32) * 255]).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


cap = capacete().filter(ImageFilter.GaussianBlur(16))
fundo = np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)
random.seed(3)
GOTAS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(6, 26), random.uniform(0.15, 0.5), random.uniform(8, 30)) for _ in range(70)]


def txt(d, xy, s, f, cor, a):
    if a > 0.01:
        d.text(xy, s, font=f, fill=cor + (int(255 * cl(a)),), anchor='mm')


def quadro(t):
    img = Image.fromarray(fundo).convert('RGBA')
    # capacete com zoom lento
    z = 1.0 + 0.06 * t / T
    c = cap.resize((int(1000 * z), int(1000 * z)))
    camada = Image.new('RGBA', img.size, (0, 0, 0, 0))
    camada.paste(c, (int(W / 2 - c.width / 2 + 60), int(1180 - c.height / 2)), c)
    a = np.asarray(camada).astype(np.float32); a[..., 3] *= 0.7
    img = Image.alpha_composite(img, Image.fromarray(a.astype(np.uint8)))
    # chuva em bokeh descendo devagar
    bok = Image.new('RGBA', img.size, (0, 0, 0, 0)); db = ImageDraw.Draw(bok)
    for x, y, r, al, v in GOTAS:
        yy = (y + v * t) % H
        db.ellipse((x - r, yy - r, x + r, yy + r), fill=(200, 210, 230, int(70 * al)))
    img = Image.alpha_composite(img, bok.filter(ImageFilter.GaussianBlur(4)))
    d = ImageDraw.Draw(img)
    a1 = 1 - ap(t, 6.2, 0.5)
    txt(d, (W / 2, 430), '“Sofremos mais', SER(72), B, a1)
    txt(d, (W / 2, 520), 'na imaginação', SER(72), B, a1)
    txt(d, (W / 2, 610), 'do que na realidade.”', ITA(72), G, a1)
    txt(d, (W / 2, 700), 'Sêneca, Cartas a Lucílio, 13.4', ITA(34), C, a1)
    a2 = jan(t, 6.8, 20)
    txt(d, (W / 2, 470), 'Coragem não é', SER(72), B, a2)
    txt(d, (W / 2, 560), 'não sentir medo.', SER(72), B, a2)
    txt(d, (W / 2, 670), 'É sentir e ir mesmo assim.', ITA(64), G, ap(t, 7.8))
    if ap(t, 9.4) > 0:
        estilo.texto_espacado(d, (W / 2, 1470), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 500), C + (int(255 * ap(t, 9.4)),), 6)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.5, 0.5))


saida = Path(sys.argv[1])
if len(sys.argv) > 2:
    for s in sys.argv[2].split(','):
        Image.fromarray(np.clip(quadro(float(s)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    sys.exit()
ff = midia.gravador(saida, estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(quadro(k / FPS)))
ff.stdin.close(); ff.wait(); print('ok')
