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
T1, T2, T = 3.6, 7.6, 10.8   # fim do vídeo, início do @, fim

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


def icone(d, cx, cy, r, a):
    c = (255, 255, 255, int(255 * a))
    d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), radius=int(r * .55), outline=c, width=max(3, r // 7))
    d.ellipse((cx - r * .45, cy - r * .45, cx + r * .45, cy + r * .45), outline=c, width=max(3, r // 7))
    d.ellipse((cx + r * .52 - r * .1, cy - r * .55 - r * .1, cx + r * .52 + r * .1, cy - r * .55 + r * .1), fill=c)


rec = midia.gravador(saida, estatico=False)
for i in range(int(T * FPS)):
    t = i / FPS
    if t < T1:
        fr = quadros[min(int(t * fps_in), len(quadros) - 1)].astype(np.float32) * TOPO
        im = Image.fromarray(fr.clip(0, 255).astype(np.uint8)).convert('RGBA')
    else:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if t < T1:
        f = SER(78)
        for k, l in enumerate(critica):
            s = ('“' if k == 0 else '') + l + ('”' if k == len(critica) - 1 else '')
            centro(d, 300 + k * 92, s, f, BR, 1.0, 2)
    elif t < T2:
        a = ap(t, T1 + 0.3)
        x0, y0, x1, y1 = 70, 780, W - 70, 980
        d.rounded_rectangle((x0, y0, x1, y1), radius=22, fill=(38, 39, 44, int(255 * a)))
        d.text((x0 + 44, y0 + 38), 'Seu painel', font=SANS(46, True), fill=(255, 255, 255, int(255 * a)))
        d.text((x0 + 44, y0 + 116), '↗', font=SANS(38), fill=(90, 200, 110, int(255 * a)))
        d.text((x0 + 92, y0 + 118), numero, font=SANS(34), fill=(190, 190, 196, int(255 * a)))
    else:
        a = ap(t, T2)
        icone(d, W // 2, 860, 90, a)
        centro(d, 1000, '@MENTE_MULHER_ESTOICA', SANS(44, True), (255, 255, 255), a)
    im = Image.alpha_composite(im, lay).convert('RGB')
    rec.stdin.write(im.tobytes())
rec.stdin.close(); rec.wait()
print('ok', saida)
