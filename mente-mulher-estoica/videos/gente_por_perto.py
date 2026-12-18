"""Reel "Tem gente que eu queria por perto todo dia" sobre vídeo de estrada da Simone (texto no preto de cima).
O vídeo base já tem um texto antigo no meio; uma faixa desfocada e escura cobre essa área
e recebe o texto novo. Uso: python3 gente_por_perto.py entrada.mov saida.mp4 [t1,t2]"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path
import estilo, midia

W, H, FPS, T = 1080, 1920, 30, 14.0
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
B, G = (245, 241, 233), estilo.DOURADO
Y0, Y1 = 1080, 2100          # faixa que esconde o texto antigo (y 1170 a 1720) até o fim da tela

entrada, saida = sys.argv[1], Path(sys.argv[2])
cap = cv2.VideoCapture(entrada)
fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
quadros = []
while len(quadros) < int(T * fps_in) + 2:
    ok, fr = cap.read()
    if not ok:
        break
    quadros.append(cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4))

yy = np.arange(H)[:, None, None].astype(np.float32)
mask = np.clip(np.minimum((yy - Y0) / 110, (Y1 - yy) / 110), 0, 1)


def ap(t, t0, d=0.6): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0


def txt(d, y, s, f, cor, a):
    if a <= 0:
        return
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=cor + (int(255 * a),),
           stroke_width=2, stroke_fill=(0, 0, 0, int(160 * a)))


def quadro(k):
    t = k / FPS
    fr = quadros[min(int(t * fps_in), len(quadros) - 1)]
    rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32)
    borr = cv2.GaussianBlur(rgb, (0, 0), 28) * 0.55
    base = rgb * (1 - mask) + borr * mask
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert('RGBA')
    camada = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    txt(d, 190, 'Tem gente que eu queria', SER(70), B, 1.0)
    txt(d, 275, 'por perto todo dia.', SER(70), B, 1.0)
    txt(d, 390, 'Não pra resolver nada.', SER(60), B, ap(t, 3.4))
    txt(d, 470, 'Só pra ficar em paz junto.', ITA(68), G, ap(t, 6.6))
    a4 = ap(t, 10.4)
    txt(d, 1610, 'Me segue para ter mais paz nas suas relações.', ITA(36), (215, 205, 190), a4)
    if a4 > 0:
        estilo.texto_espacado(d, (W / 2, 1700), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 600),
                              G + (int(230 * a4),), 6)
    img = Image.alpha_composite(img, camada)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.4, 0.4))


if len(sys.argv) > 3:
    for s in sys.argv[3].split(','):
        Image.fromarray(np.clip(quadro(int(float(s) * FPS)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    print('ok')
    sys.exit()

g = midia.gravador(str(saida), estatico=False)
for k in range(int(T * FPS)):
    g.stdin.write(np.clip(quadro(k), 0, 255).astype(np.uint8).tobytes())
g.stdin.close(); g.wait()
print('ok')
