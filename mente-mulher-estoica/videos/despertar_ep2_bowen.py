"""O Despertar da Consciência, episódio 2: Bowen (diferenciação do self).
Linhas da família balançam; a linha de "Você" balança junto (fusão) e depois
encontra o próprio ritmo sem soltar os fios (diferenciação, não rompimento).
Texto autoral, inspirado em Murray Bowen (teoria dos sistemas familiares). Sem áudio:
a música é escolhida dentro do Instagram.
Uso: python3 despertar_ep2_bowen.py saida.mp4 [t1,t2,...]   (com tempos, salva PNGs de conferência)
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

W, H, FPS = 1080, 1920, 30
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
T = 25.0
LINHAS = [(190, 'Avó', (196, 170, 220)), (365, 'Mãe', (220, 130, 150)), (540, 'Você', G),
          (715, 'Pai', (150, 180, 230)), (890, 'Avô', (220, 220, 200))]
Y0, Y1 = 640, 1240
fundo = np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)


def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.5): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1): return ap(t, t0) * (1 - ap(t, t1 - 0.4, 0.4))
def rgba(c, a): return c + (int(255 * cl(a)),)


def onda_familia(y, t, i, amp):
    return amp * math.sin(y / 95 + t * 1.6 + i * 0.9) + 0.4 * amp * math.sin(y / 41 - t * 2.3 + i)


def amplitudes(t):
    agita = 14 + 26 * ap(t, 4.6, 1.2)            # a família se agita
    fusao = 1 - ap(t, 14.6, 2.2)                 # a sua linha deixa de copiar
    return agita, fusao


def x_linha(i, y, t):
    agita, fusao = amplitudes(t)
    x0 = LINHAS[i][0]
    if i != 2:
        return x0 + onda_familia(y, t, i, agita)
    copia = sum(onda_familia(y, t, j, agita) for j in (1, 3)) / 2   # balança junto com mãe e pai
    propria = 9 * math.sin(y / 160 + t * 0.6)                        # ritmo próprio, calmo
    return x0 + copia * fusao + propria * (1 - fusao)


F1, F2 = estilo.playfair(60), estilo.playfair(60, True)
FM, FMi = estilo.playfair(50), estilo.playfair(50, True)


def txt(d, xy, s, f, cor, a, anc='mm'):
    if a > 0.01:
        d.text(xy, s, font=f, fill=rgba(cor, a), anchor=anc)


TEXTOS = [  # (t0, t1, linha1, linha2)
    (-1.0, 4.4, 'Você saiu de casa.', 'Mas a casa saiu de você?'),
    (4.6, 9.4, 'Quando a família se agita,', 'você se agita junto?'),
    (9.6, 14.4, 'Murray Bowen chamou de', 'diferenciação do self'),
    (14.6, 19.6, 'Não é cortar os laços.', 'É continuar ligada sem deixar de ser você.'),
    (19.8, 26.0, 'Você consegue discordar da sua família', 'sem deixar de ser você?'),
]


def quadro(t):
    img = Image.fromarray(fundo).convert('RGBA')
    brilho = Image.new('RGBA', img.size, (0, 0, 0, 0)); db = ImageDraw.Draw(brilho)
    cam = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(cam)
    fim = 1 - ap(t, T - 0.8, 0.6)
    _, fusao = amplitudes(t)
    ys = np.arange(Y0, Y1 + 1, 8)
    # fios entre você e mãe/pai: continuam ligados o vídeo todo
    for y in (760, 940, 1120):
        for j in (1, 3):
            a, b = (x_linha(2, y, t), y), (x_linha(j, y, t), y)
            d.line([a, b], fill=rgba((235, 225, 210), (0.22 + 0.2 * fusao) * fim), width=2)
    for i, (x0, nome, cor) in enumerate(LINHAS):
        pts = [(x_linha(i, y, t), y) for y in ys]
        db.line(pts, fill=rgba(cor, 0.55 * fim), width=18, joint='curve')
        d.line(pts, fill=rgba(cor, fim), width=5, joint='curve')
        txt(d, (x0, Y0 - 50), nome, estilo.playfair(34, True), cor, fim)
    # ponto de luz na sua linha
    yv = Y0 + (Y1 - Y0) * (0.5 + 0.45 * math.sin(t * 0.7))
    xv = x_linha(2, yv, t)
    db.ellipse((xv - 22, yv - 22, xv + 22, yv + 22), fill=rgba(G, 0.7 * fim))
    d.ellipse((xv - 8, yv - 8, xv + 8, yv + 8), fill=rgba((255, 245, 220), fim))
    img = Image.alpha_composite(img, brilho.filter(ImageFilter.GaussianBlur(10)))
    img = Image.alpha_composite(img, cam)
    d = ImageDraw.Draw(img)
    for t0, t1, l1, l2 in TEXTOS:
        a = (1.0 if t0 < 0 and t < t1 - 0.4 else jan(t, t0, t1)) if t0 < 0 else jan(t, t0, t1)
        if t0 < 0:
            a = 1 - ap(t, t1 - 0.4, 0.4)
        a *= fim
        f2 = FMi if len(l2) > 30 else F2
        f1 = FM if len(l1) > 30 else F1
        txt(d, (W / 2, 300), l1, f1, B, a)
        txt(d, (W / 2, 385), l2, f2, G, a)
    a = ap(t, 20.6) * fim
    txt(d, (W / 2, 1400), 'Inspirado em Murray Bowen, teoria dos sistemas familiares', estilo.playfair(28, True), C, a)
    if a > 0:
        estilo.texto_espacado(d, (W / 2, 1470), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 500), rgba(C, a), 6)
    return np.asarray(img.convert('RGB'), np.float32) * (1 - ap(t, T - 0.5, 0.5))


saida = Path(sys.argv[1])
if len(sys.argv) > 2:
    for s in sys.argv[2].split(','):
        Image.fromarray(np.clip(quadro(float(s)), 0, 255).astype(np.uint8)).save(saida.with_name(f'{saida.stem}_{s}.png'))
    sys.exit()
ff = midia.gravador(saida, estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(quadro(k / FPS)))
ff.stdin.close(); ff.wait()
print('ok')
