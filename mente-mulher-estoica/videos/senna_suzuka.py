"""Reel Senna em Suzuka: trecho curto da câmera de bordo com texto sobre coragem e a frase de Sêneca.
Vídeo enviado pela Simone (crédito na legenda). Sem áudio: a música entra no Instagram.
Uso: python3 senna_suzuka.py entrada.mp4 saida.mp4 [t1,t2]
"""
import sys, cv2, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 13.0
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
B, G, C = (245, 241, 233), estilo.DOURADO, (170, 166, 160)
VY = 520                                   # topo do vídeo nítido (1080 x 1350)


def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.5): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1): return ap(t, t0) * (1 - ap(t, t1 - 0.4, 0.4))


def txt(d, xy, s, f, cor, a):
    if a > 0.01:
        d.text(xy, s, font=f, fill=cor + (int(255 * cl(a)),), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, int(160 * cl(a))))


ent, saida = sys.argv[1], Path(sys.argv[2])
cap = cv2.VideoCapture(ent)
quadros = []
while len(quadros) < int(T * FPS):
    ok, fr = cap.read()
    if not ok: break
    quadros.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))


def sepia(im):
    # mesmo tom dos outros posts do Senna (senna_frase.py)
    g = ImageOps.autocontrast(im.convert('L'), cutoff=1)
    return ImageOps.colorize(g, (28, 20, 12), (236, 214, 178), mid=(130, 104, 72))


def quadro(k):
    t = k / FPS
    v = sepia(Image.fromarray(quadros[min(k, len(quadros) - 1)]))
    fundo = v.resize((W, int(W * v.height / v.width))).resize((W * 2, int(W * 2 * v.height / v.width)))
    fundo = fundo.crop(((fundo.width - W) // 2, 0, (fundo.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(30))
    img = Image.blend(Image.new('RGB', (W, H)), fundo, 0.18).convert('RGBA')
    nit = v.resize((W, 1350), Image.LANCZOS)
    img.paste(nit, (0, VY))
    # escurece o topo do vídeo para o texto
    grad = np.zeros((H, W, 4), np.uint8)
    for y in range(VY, VY + 120):
        grad[y, :, 3] = int(120 * (1 - (y - VY) / 120))
    img = Image.alpha_composite(img, Image.fromarray(grad))
    d = ImageDraw.Draw(img)
    a1 = 1 - ap(t, 4.4, 0.4)
    txt(d, (W / 2, 330), 'Coragem não é', SER(74), B, a1)
    txt(d, (W / 2, 420), 'não sentir medo.', SER(74), B, a1)
    a2 = jan(t, 4.6, 8.9)
    txt(d, (W / 2, 375), 'É sentir e ir mesmo assim.', ITA(70), G, a2)
    a3 = ap(t, 9.0)
    txt(d, (W / 2, 290), '“Sofremos mais na imaginação', SER(56), B, a3)
    txt(d, (W / 2, 370), 'do que na realidade.”', ITA(60), G, a3)
    txt(d, (W / 2, 445), 'Sêneca, Cartas a Lucílio, 13.4', ITA(36), C, a3)
    if ap(t, 9.6) > 0:
        estilo.texto_espacado(d, (W / 2, 1600), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 600), (240, 240, 240, int(230 * ap(t, 9.6))), 6)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.4, 0.4))


if len(sys.argv) > 3:
    for s in sys.argv[3].split(','):
        Image.fromarray(np.clip(quadro(int(float(s) * FPS)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    sys.exit()
ff = midia.gravador(saida, estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(quadro(k)))
ff.stdin.close(); ff.wait(); print('ok')
