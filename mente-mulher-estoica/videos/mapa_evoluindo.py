"""Reels em mapa "Sinais de que você está evoluindo": a página vai sendo desenhada. Raios para baixo: o que você larga;
raios para cima: o que fica. Fecho com o teste de Epicteto sobre quem fala mal de você.
Formato do mapa inspirado em @satori.108 (mesmo padrão de mapa_agora_video.py). Tema: lista que circula nas redes, texto próprio.
Fontes: Epicteto, Manual 33.2, 33.9 e 50; Sêneca, Cartas a Lucílio 3 e 7.
Duração: 45 s (roteiro em 24 s esticado por LENTO). Uso: python3 mapa_evoluindo.py saida.mp4 [capa.png] [t1,t2,... para prévia]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 45.0
LENTO = 24.0 / 45.0   # o roteiro foi escrito em 24 s; o vídeo roda mais devagar para dar tempo de ler
OY = 0
FT = Path(__file__).with_name('fontes')
def F(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
TINTA, CINZA, PAPEL, PILULA = (38, 35, 32), (95, 90, 84), (238, 234, 226), (222, 217, 207)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.6): return cl((t - t0) / d)

rng = np.random.default_rng(7)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vin = 1 - 0.10 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
PAPEL_IM = np.clip(np.array(PAPEL, np.float32)[None, None] * vin[..., None] + rng.normal(0, 3.2, (H, W, 1)), 0, 255).astype(np.uint8)

# ---- elementos pré-desenhados: (camada recortada, x, y) ----
def camada_texto(s, f, cor=TINTA, anchor='mm', ang=0):
    w = int(f.getlength(s)) + 20; h = int(f.size * 1.7)
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((w / 2, h / 2), s, font=f, fill=cor + (255,), anchor='mm')
    if ang: lay = lay.rotate(ang, resample=Image.BICUBIC, expand=True)
    return lay
def em(xy, lay, anchor='mm'):
    x, y = xy; y += OY
    if anchor == 'lm': x -= 10
    else: x -= lay.width / 2
    return (lay, int(x), int(y - lay.height / 2))
def pilula(cx, cy, s, f, fundo=PILULA, cor=TINTA):
    w = int(f.getlength(s) + 44); lay = Image.new('RGBA', (w + 4, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((2, 3, w + 2, 57), radius=27, fill=fundo + (255,)); d.text((w / 2 + 2, 30), s, font=f, fill=cor + (255,), anchor='mm')
    return (lay, int(cx - lay.width / 2), int(cy + OY - 30))

C = (540, 1010)
# paleta de caderno de estudo: cada cor é uma pergunta que a pessoa faz a si mesma (metacognição)
CORAL, CORAL_C = (196, 84, 70), (246, 214, 206)     # o que pesa
VERDE, VERDE_C = (46, 132, 104), (206, 234, 220)    # o que fica
LILAS_C = (226, 214, 242)                            # você
AMARELO = (250, 226, 120)                            # marca-texto e post-it
def marca(x0, y, x1, cor, t, t0, d=0.6):
    """Traço de marca-texto que se desenha da esquerda para a direita."""
    p = ap(t, t0, d)
    if p <= 0: return None
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle((x0, y - 26, x0 + (x1 - x0) * p, y + 22), radius=10, fill=cor + (215,))
    return lay
E = {}
E['tit'] = [em((90, 370), camada_texto('Evoluir não é ganhar.', F('Regular', 76)), 'lm'),
            em((90, 458), camada_texto('É largar o que pesa', F('Regular', 76)), 'lm'),
            em((90, 552), camada_texto('e ficar com o que soma.', F('Italic', 84)), 'lm')]
E['lar'] = [pilula(230, C[1] - 64, 'O que você larga', F('Italic', 42), CORAL_C, CORAL)]
E['fic'] = [pilula(870, C[1] + 64, 'O que fica', F('Italic', 42), VERDE_C, VERDE)]
E['voc'] = [pilula(C[0], 760, 'Você', F('Italic', 46), LILAS_C)]
E['tes'] = [pilula(C[0], 1290, 'E quando falam mal de você?', F('Italic', 42), AMARELO)]
E['res'] = [[em((C[0], 1365 + i * 52), camada_texto(s, F('Italic', 42)))] for i, s in enumerate(
    ['Em vez de se defender:', '“Não conhecia meus outros defeitos,', 'senão teria falado deles também.”'])]
E['rod'] = [em((W / 2, 1640), camada_texto('Epicteto, Manual, 33.2, 33.9 e 50', F('Italic', 34), CINZA)),
            em((W / 2, 1688), camada_texto('Sêneca, Cartas a Lucílio, 3 e 7', F('Italic', 34), CINZA))]
def centro(linhas, f, y0=140):
    ls = [camada_texto(s, f) for s in linhas]
    return [(l, int(W / 2 - l.width / 2), int(y0 + i * 80 - l.height / 2)) for i, l in enumerate(ls)]
E['gan'] = centro(['Sinais de que você', 'está evoluindo'], F('Italic', 70))
E['ped'] = centro(['Qual destes sinais', 'você já percebeu em você?'], F('Italic', 62))
E['arr'] = [(l, int(W / 2 - l.width / 2), int(1860 - l.height / 2)) for l in [camada_texto('@mente_mulher_estoica', F('Regular', 30), CINZA)]]
def postit(linhas):
    lay = Image.new('RGBA', (340, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((14, 14, 326, 236), fill=(0, 0, 0, 40)); d.rectangle((6, 6, 318, 228), fill=AMARELO + (255,))
    for i, (l, f) in enumerate(linhas): d.text((162, 55 + i * 46), l, font=f, fill=TINTA + (255,), anchor='mm')
    lay = lay.rotate(-5, resample=Image.BICUBIC, expand=True)
    return [(lay, 245 - lay.width // 2, 785 - lay.height // 2)]
E['pos'] = postit([('Pausa:', F('Medium', 38)), ('qual raio vermelho', F('Italic', 36)), ('ainda puxa', F('Italic', 36)), ('você?', F('Italic', 36))])
fr = F('Italic', 40)
RAIOS = []
def raio(s, ang, L, lado, t0):
    a = math.radians(ang); u = (lado * math.cos(a), -lado * math.sin(a))
    end = (C[0] + L * u[0], C[1] + L * u[1]); wl = fr.getlength(s); k = L - wl / 2 - 18; n = (-math.sin(a), -math.cos(a))
    cor = CORAL if lado < 0 else VERDE
    lay = camada_texto(s, fr, cor=cor, ang=ang); p = (C[0] + k * u[0] + 30 * n[0], C[1] + k * u[1] + 30 * n[1])
    risco = ((p[0] - u[0] * wl / 2, p[1] - u[1] * wl / 2 + 4), (p[0] + u[0] * wl / 2, p[1] + u[1] * wl / 2 + 4))
    RAIOS.append((end, (lay, int(p[0] - lay.width / 2), int(p[1] + OY - lay.height / 2)), t0, cor, lado, risco, u, n))
for i, s in enumerate(['Fofoca', 'Drama', 'Explicar demais', 'Ter razão a todo custo']): raio(s, 10 + i * 11, 510, -1, 3.0 + i * 1.1)
for i, s in enumerate(['Silêncio', 'Rotina', 'Palavra cumprida', 'Gente que soma']): raio(s, 10 + i * 11, 480, 1, 8.0 + i * 1.1)

f_t = F('Regular', 76); f_i = F('Italic', 84)
x2 = 80 + f_t.getlength('É '); x3 = 80 + f_i.getlength('e ')
MARCAS_TIT = [(None, 466, x2, x2 + f_t.getlength('largar o que pesa') + 6, CORAL_C, 0.4),
              (None, 562, x3, x3 + f_i.getlength('ficar com o que soma') + 6, VERDE_C, 0.9)]
fq = F('Italic', 42); wq = fq.getlength('“Não conhecia meus outros defeitos,'); xq = 540 - wq / 2 + fq.getlength('“Não conhecia ')
MARCAS = [(None, 1421, xq - 4, xq + fq.getlength('meus outros defeitos') + 4, AMARELO, 15.0)]   # "meus outros defeitos"
def colar(base, itens, a):
    if a <= 0.01: return
    for lay, x, y in itens:
        if a < 0.99:
            lay = lay.copy(); lay.putalpha(lay.getchannel('A').point(lambda v: int(v * a)))
        base.alpha_composite(lay, (x, y))
def pontos(d, p0, p1, frac, passo=9, cor=CINZA):
    n = int(math.dist(p0, p1) / passo)
    for i in range(int(n * frac)):
        x = p0[0] + (p1[0] - p0[0]) * i / n; y = p0[1] + (p1[1] - p0[1]) * i / n + OY
        d.ellipse((x - 2.2, y - 2.2, x + 2.2, y + 2.2), fill=cor)

def quadro(t):
    im = Image.fromarray(PAPEL_IM).convert('RGBA'); d = ImageDraw.Draw(im)
    colar(im, E['gan'], 1 - ap(t, 18.6, 0.5))
    for lay_m, y_m, x0_m, x1_m, cor_m, t_m in MARCAS_TIT:
        m = marca(x0_m, y_m, x1_m, cor_m, t, t_m)
        if m: im.alpha_composite(m)
    colar(im, E['tit'], 1)                                       # título inteiro desde o primeiro quadro
    d = ImageDraw.Draw(im)
    lp = ap(t, -0.15, 1.4)                                         # linha já se desenhando no quadro zero
    if lp > 0:
        x1 = 40 + (1020 - 40) * lp; d.line([(40, C[1] + OY), (x1, C[1] + OY)], fill=TINTA, width=3)
        if lp >= 1: d.polygon([(1040, C[1] + OY), (1018, C[1] + OY - 11), (1018, C[1] + OY + 11)], fill=TINTA)
    colar(im, E['lar'], ap(t, 1.6)); colar(im, E['fic'], ap(t, 7.4))
    colar(im, E['voc'], ap(t, 2.0)); pontos(d, (C[0], 798), (C[0], 1250), ap(t, 12.6, 1.0))
    for i, (lay_m, y_m, x0_m, x1_m, cor_m, t_m) in enumerate(MARCAS):
        m = marca(x0_m, y_m, x1_m, cor_m, t, t_m)
        if m: im.alpha_composite(m)
    d = ImageDraw.Draw(im)
    for end, rot, t0, cor, lado, risco, u, n in RAIOS:
        pontos(d, C, end, ap(t, t0, 0.7), cor=cor); colar(im, [rot], ap(t, t0 + 0.5, 0.4))
        if lado < 0:   # o que pesa é riscado, como em anotação de estudo
            pr = ap(t, 12.4 + 0.25 * RAIOS.index((end, rot, t0, cor, lado, risco, u, n)), 0.4)
            if pr > 0:
                (ax, ay), (bx, by) = risco
                d.line([(ax, ay), (ax + (bx - ax) * pr, ay + (by - ay) * pr)], fill=CORAL, width=4)
        else:          # o que fica ganha um check
            pc = ap(t, t0 + 0.9, 0.3)
            if pc > 0:
                ex, ey = end[0] + 22, end[1] - 4
                pts = [(ex - 12, ey), (ex - 3, ey + 10), (ex + 14, ey - 14)]
                d.line(pts[:2] if pc < 0.5 else pts, fill=VERDE, width=6, joint='curve')
    d.ellipse((C[0] - 11, C[1] + OY - 11, C[0] + 11, C[1] + OY + 11), fill=TINTA)
    colar(im, E['pos'], ap(t, 12.8, 0.4))
    colar(im, E['tes'], ap(t, 13.4))
    for i, it in enumerate(E['res']): colar(im, it, ap(t, 14.2 + i * 0.8, 0.4))
    colar(im, E['rod'], ap(t, 17.0))
    colar(im, E['ped'], ap(t, 19.0))
    colar(im, E['arr'], 1)
    return im.convert('RGB')

saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
def capa_impacto(caminho):
    """Capa: título enorme com marca-texto e o mapa colorido completo embaixo, dentro do recorte 3:4 da grade."""
    mapa = quadro(17.6).crop((0, 640, W, 1500))
    im = Image.fromarray(PAPEL_IM).convert('RGBA')
    fa, fb = F('Medium', 112), F('Italic', 170)
    xb = W / 2 - fb.getlength('evoluindo') / 2
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((xb - 16, 560, xb + fb.getlength('evoluindo') + 16, 650), radius=14, fill=AMARELO + (235,))
    im.alpha_composite(lay)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 330), 'Sinais de que', font=fa, fill=TINTA, anchor='mm')
    d.text((W / 2, 450), 'você está', font=fa, fill=TINTA, anchor='mm')
    d.text((W / 2, 585), 'evoluindo', font=fb, fill=TINTA, anchor='mm')
    d.text((W / 2, 715), '(e talvez nem tenha percebido)', font=F('Italic', 50), fill=CORAL, anchor='mm')
    papel = Image.fromarray(PAPEL_IM).crop((0, 640, W, 1500))
    dif = np.abs(np.asarray(mapa, np.int16) - np.asarray(papel, np.int16)).sum(2)
    masc = Image.fromarray(np.clip((dif - 18) * 6, 0, 255).astype(np.uint8))   # só a tinta, sem o retângulo do papel
    tam = (int(W * 0.9), int(mapa.height * 0.9))
    im.paste(mapa.resize(tam, Image.LANCZOS), ((W - tam[0]) // 2, 790), masc.resize(tam, Image.LANCZOS))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 1860), '@mente_mulher_estoica', font=F('Regular', 30), fill=CINZA, anchor='mm')
    im.convert('RGB').save(caminho)
if capa: capa_impacto(capa)
if len(sys.argv) > 3:
    for tt in [float(v) for v in sys.argv[3].split(',')]: quadro(tt).save(saida.with_name(f'evol_{tt:05.1f}.png'))
    sys.exit()
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for k in range(int(T * FPS)):
    t = k / FPS
    ff.stdin.write((np.asarray(quadro(t * LENTO), np.float32) * cl((T - t) / 0.5)).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida); print('ok', saida)
