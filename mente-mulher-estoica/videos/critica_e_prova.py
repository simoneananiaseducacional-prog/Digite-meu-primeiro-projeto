"""Reel no modelo "crítica entre aspas e resposta com prova" (aprendizado 069, referência @luisedu.gomes).
1) vídeo da Simone com a crítica entre aspas no alto; 2) tela preta com o card "Seu painel" e o número real;
3) ícone e @. Sem música (escolhida no Instagram). Uso:
    python3 critica_e_prova.py entrada.mov saida.mp4 "Ela posta como se|fosse influencer" "1,3 mi visualizações nos últimos 30 dias."
"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import estilo, midia

W, H, FPS = 1080, 1920, 30
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
SANS = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s)
BR = (248, 246, 240)

entrada, saida, critica, numero = sys.argv[1], Path(sys.argv[2]), sys.argv[3].split('|'), sys.argv[4]
INICIO = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0   # segundo do vídeo de entrada onde começa o trecho
T1, T2, T = 3.0, 6.8, 10.8   # fim do vídeo, ícone grande no centro, fim (tempos do modelo)

cap = cv2.VideoCapture(entrada)
cap.set(cv2.CAP_PROP_POS_MSEC, INICIO * 1000)
quadros = []
while True:
    ok, fr = cap.read()
    if not ok:
        break
    h, w = fr.shape[:2]; s = max(W / w, H / h)
    fr = cv2.resize(fr, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_LANCZOS4)
    y0, x0 = (fr.shape[0] - H) // 2, (fr.shape[1] - W) // 2
    quadros.append(cv2.cvtColor(fr[y0:y0 + H, x0:x0 + W], cv2.COLOR_BGR2RGB))
fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
_y = np.arange(H)
TOPO = (1 - 0.55 * np.clip(1 - (_y - 200) / 500, 0, 1))[:, None, None].astype(np.float32)


def ap(t, t0, d=0.5): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0


def centro(d, y, s, f, cor, a=1.0, stroke=0):
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=cor + (int(255 * a),), stroke_width=stroke, stroke_fill=(0, 0, 0, int(180 * a)))


AMAR = (237, 249, 179)            # amarelo-claro da frase no modelo
CONDENSADA = lambda s: ImageFont.truetype(str(FON / 'BebasNeue-Regular.ttf'), s)
ARROBA = '@MENTE_MULHER_ESTOICA'


def gradiente(tam):
    g = np.zeros((tam, tam, 3), np.float32)
    cores = [(254, 218, 117), (250, 126, 30), (214, 41, 118), (150, 47, 191), (79, 91, 213)]
    yy, xx = np.mgrid[0:tam, 0:tam]
    u = ((tam - yy) + xx) / (2 * tam) * (len(cores) - 1)
    for k in range(len(cores) - 1):
        m = np.clip(u - k, 0, 1)[..., None] * ((u >= k) & (u < k + 1))[..., None]
        sel = ((u >= k) & (u < k + 1))[..., None]
        g = np.where(sel, np.array(cores[k]) * (1 - m) + np.array(cores[k + 1]) * m, g)
    return Image.fromarray(g.astype(np.uint8)).convert('RGBA')


def icone(base, cx, cy, r, a, cor=0.0):
    """Ícone do Instagram em contorno; cor=1 pinta com o degradê do app."""
    tam = 2 * r + 8
    m = Image.new('L', (tam, tam), 0); d = ImageDraw.Draw(m); c = r + 4; lw = max(3, int(r * .16))
    d.rounded_rectangle((c - r, c - r, c + r, c + r), radius=int(r * .55), outline=255, width=lw)
    d.ellipse((c - r * .46, c - r * .46, c + r * .46, c + r * .46), outline=255, width=lw)
    d.ellipse((c + r * .5 - r * .12, c - r * .5 - r * .12, c + r * .5 + r * .12, c - r * .5 + r * .12), fill=255)
    m = m.point(lambda v: int(v * a))
    branco = Image.new('RGBA', (tam, tam), (255, 255, 255, 255))
    pint = Image.blend(branco, gradiente(tam), cor) if cor > 0 else branco
    pint.putalpha(m)
    base.alpha_composite(pint, (int(cx - c), int(cy - c)))


def pulso(t, t0, t1):
    """0 -> 1 -> 0 entre t0 e t1 (o ícone fica colorido e volta ao branco)."""
    if t <= t0 or t >= t1: return 0.0
    u = (t - t0) / (t1 - t0)
    return estilo.suavizar(min(u * 3, 1)) * estilo.suavizar(min((1 - u) * 3, 1))


rec = midia.gravador(saida, estatico=False)
for i in range(int(T * FPS)):
    t = i / FPS
    if t < T1:
        fr = quadros[min(int(t * fps_in), len(quadros) - 1)].astype(np.float32) * TOPO
        im = Image.fromarray(fr.clip(0, 255).astype(np.uint8)).convert('RGBA')
    else:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    canto = 1.0 if t < T2 else 1 - 0.8 * ap(t, T2, 0.4)          # canto e painel apagam quando o ícone grande entra
    # frase entre aspas, só sobre o vídeo
    if t < T1:
        f = SER(80)
        for k, l in enumerate(critica):
            s = ('“' if k == 0 else '') + l + ('”' if k == len(critica) - 1 else '')
            centro(d, 392 + k * 84, s, f, AMAR, 1.0, 1)
    # ícone e @ no canto direito, desde o começo
    fa = CONDENSADA(40); wa = d.textlength(ARROBA, font=fa)
    d.text((992 - wa, 582), ARROBA, font=fa, fill=(255, 255, 255, int(255 * canto)), stroke_width=1 if t < T1 else 0, stroke_fill=(0, 0, 0, 120))
    # painel, depois que o vídeo acaba
    if t >= T1:
        a = canto
        d.rectangle((60, 948, 1019, 1083), fill=(10, 7, 15, int(255 * a)))
        d.rounded_rectangle((96, 957, 983, 1077), radius=18, fill=(30, 31, 36, int(255 * a)))
        d.text((129, 976), 'Seu painel', font=SANS(34, True), fill=(255, 255, 255, int(255 * a)))
        d.text((129, 1022), numero, font=SANS(29), fill=(170, 170, 176, int(255 * a)))
    im = Image.alpha_composite(im, lay)
    icone(im, 964, 516, 28, canto, pulso(t, T1 - 0.2, T1 + 1.2))
    if t >= T2:
        a = ap(t, T2, 0.35)
        icone(im, W // 2, 921, 88, a, pulso(t, T2 + 0.5, T2 + 2.4))
        d2 = ImageDraw.Draw(im); centro(d2, 1062, ARROBA, CONDENSADA(46), (255, 255, 255), a)
    rec.stdin.write(im.convert('RGB').tobytes())
rec.stdin.close(); rec.wait()
print('ok', saida)
