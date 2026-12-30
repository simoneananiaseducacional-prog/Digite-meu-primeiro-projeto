"""Reel "Aprendi a tomar café com a minha raiva" sobre o vídeo animado da Simone com o leão (imagem de IA).
Texto na fonte da página, numa faixa escurecida acima da área da legenda do Instagram.
Uso: python3 cafe_com_a_raiva.py entrada.mov saida.mp4 [t1,t2]"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import estilo, midia

W, H, FPS = 1080, 1920, 30
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
B, G = (245, 241, 233), estilo.DOURADO

entrada, saida = sys.argv[1], Path(sys.argv[2])
cap = cv2.VideoCapture(entrada)
fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
T = min(cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps_in, 29.0)
quadros = []
while True:
    ok, fr = cap.read()
    if not ok:
        break
    quadros.append(cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4))

_y = np.arange(H)
ESC = (1 - 0.88 * np.clip((_y - 960) / 220, 0, 1) * np.clip((1640 - _y) / 160, 0, 1))[:, None, None].astype(np.float32)


def ap(t, t0, d=0.6): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0


def txt(d, y, s, f, cor, a):
    if a <= 0:
        return
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=cor + (int(255 * a),),
           stroke_width=3, stroke_fill=(0, 0, 0, int(200 * a)))


def quadro(k):
    t = k / FPS
    fr = quadros[min(int(t * fps_in), len(quadros) - 1)]
    rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32) * ESC
    img = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert('RGBA')
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    txt(d, 1160, 'Aprendi a tomar café com a minha raiva.', SER(58), B, 1.0)
    txt(d, 1250, 'Ela continua aqui.', SER(58), B, ap(t, 0.22 * T))
    txt(d, 1335, 'Só não manda mais em mim.', ITA(66), G, ap(t, 0.45 * T))
    a4 = ap(t, 0.65 * T)
    if a4 > 0:
        estilo.texto_espacado(d, (W / 2, 1460), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 600), G + (int(230 * a4),), 6)
    img = Image.alpha_composite(img, cam)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.4, 0.4))


if len(sys.argv) > 3:
    for s in sys.argv[3].split(','):
        Image.fromarray(np.clip(quadro(int(float(s) * FPS)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    print('ok'); sys.exit()

g = midia.gravador(str(saida), estatico=False)
for k in range(int(T * FPS)):
    g.stdin.write(np.clip(quadro(k), 0, 255).astype(np.uint8).tobytes())
g.stdin.close(); g.wait()
print('ok')
