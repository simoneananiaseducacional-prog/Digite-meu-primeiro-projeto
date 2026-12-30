"""Série O Despertar da Consciência, episódio 1: Heidegger (planejamento em conteudos/o-despertar-da-consciencia.md).
Reels em mapa ilustrado (sketchnote) com desenhos que surgem aos poucos, setas e palavras-chave.
Teste visual pedido pela Simone em 16/12/2026: fundo papel claro, traço preto à mão e bonecos coloridos,
no lugar do fundo escuro com dourado. Se render menos, voltamos ao padrão antigo.

Fonte: Heidegger, Ser e Tempo (1927), §§ 27, 29, 38, 40, 54 a 60. Os textos da tela são paráfrases do roteiro
aprovado; nenhuma frase é atribuída a Heidegger como citação literal. As setas só organizam a leitura:
as cinco noções não são etapas obrigatórias.

Uso:
  python3 despertar_ep1_heidegger.py video saida.mp4 [t1,t2,... para prévias png]
  python3 despertar_ep1_heidegger.py mapa saida.png          # versão estática 4:5 para o feed
"""
import sys, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FT = Path(__file__).resolve().parent / 'fontes'
PAPEL, TINTA = (250, 246, 238), (36, 33, 31)
AZUL, TERRA, MOSTARDA, SALVIA, LILAS, PELE, CINZA = (84, 128, 186), (205, 104, 76), (226, 172, 62), (112, 160, 124), (150, 120, 182), (236, 196, 164), (128, 122, 116)
FPS = 30

def fonte(nome, t): return ImageFont.truetype(str(FT / nome), t)
F_TIT = lambda t: fonte('EBGaramond-Medium.ttf', t)
F_MAO = lambda t: fonte('Caveat[wght].ttf', t)
def escuro(c, k=0.78): return tuple(int(v * k) for v in c)
def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)

# ---------- traço à mão ----------
def tremor(pts, amp=1.6, semente=0):
    """Subdivide e ondula levemente a linha para parecer desenhada à mão (determinístico)."""
    out = []
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        n = max(2, int(math.dist(a, b) / 12))
        for k in range(n):
            u = k / n; x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u
            j = len(out) + semente * 7
            out.append((x + amp * math.sin(j * 0.9 + semente), y + amp * math.cos(j * 0.7 + 2 * semente)))
    out.append(pts[-1]); return out
def circulo(cx, cy, r, n=40, abre=0.0):
    return [(cx + r * math.cos(2 * math.pi * k / n + abre), cy + r * math.sin(2 * math.pi * k / n + abre)) for k in range(n + 1)]
def arco(cx, cy, r, a0, a1, n=18):
    return [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
def curva(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (k / n for k in range(n + 1))]

class Desenho:
    """Lista de traços (linha, cor, largura) e preenchimentos (polígono, cor) revelados por progresso 0..1."""
    def __init__(s): s.tracos, s.fundos = [], []
    def linha(s, pts, cor=TINTA, w=5, mao=True):
        s.tracos.append((tremor(pts, semente=len(s.tracos)) if mao else pts, cor, w))
    def mancha(s, pts, cor): s.fundos.append((pts, cor))
    def total(s): return sum(sum(math.dist(a, b) for a, b in zip(p, p[1:])) for p, _, _ in s.tracos) or 1
    def pintar(s, d, prog, esc=1.0, ox=0, oy=0):
        T = lambda p: [(ox + x * esc, oy + y * esc) for x, y in p]
        af = ease((prog - 0.35) / 0.4)
        for pts, cor in s.fundos:
            if af > 0:
                c = tuple(int(PAPEL[i] + (cor[i] - PAPEL[i]) * af) for i in range(3)); d.polygon(T(pts), fill=c)
        alvo = s.total() * cl(prog)
        for pts, cor, w in s.tracos:
            seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; L = sum(seg)
            if alvo <= 0: break
            if alvo >= L: d.line(T(pts), fill=cor, width=max(2, int(w * esc)), joint='curve'); alvo -= L; continue
            parte, acc = [pts[0]], 0
            for (a, b), sg in zip(zip(pts, pts[1:]), seg):
                if acc + sg >= alvo:
                    k = (alvo - acc) / sg if sg else 0; parte.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); break
                parte.append(b); acc += sg
            if len(parte) > 1: d.line(T(parte), fill=cor, width=max(2, int(w * esc)), joint='curve')
            alvo = 0

def pessoa(D, x, y, cor, h=1.0, cabelo=TINTA, bracos='baixo'):
    """Boneco simples com roupa colorida; (x, y) = pés."""
    k = h
    D.mancha([(x - 26 * k, y - 46 * k), (x + 26 * k, y - 46 * k), (x + 20 * k, y - 112 * k), (x - 20 * k, y - 112 * k)], cor)
    D.mancha(circulo(x, y - 138 * k, 22 * k, 20), PELE)
    D.mancha(arco(x, y - 140 * k, 24 * k, math.pi, 2 * math.pi, 12) + [(x + 24 * k, y - 134 * k), (x - 24 * k, y - 134 * k)], cabelo)
    D.linha(circulo(x, y - 138 * k, 22 * k, 24), TINTA, 4)
    D.linha([(x - 20 * k, y - 112 * k), (x + 20 * k, y - 112 * k), (x + 26 * k, y - 46 * k), (x - 26 * k, y - 46 * k), (x - 20 * k, y - 112 * k)], TINTA, 4)
    D.linha([(x - 12 * k, y - 46 * k), (x - 14 * k, y)], TINTA, 4); D.linha([(x + 12 * k, y - 46 * k), (x + 14 * k, y)], TINTA, 4)
    if bracos == 'baixo':
        D.linha([(x - 20 * k, y - 106 * k), (x - 34 * k, y - 60 * k)], TINTA, 4); D.linha([(x + 20 * k, y - 106 * k), (x + 34 * k, y - 60 * k)], TINTA, 4)
    else:  # abertos
        D.linha([(x - 20 * k, y - 106 * k), (x - 58 * k, y - 140 * k)], TINTA, 4); D.linha([(x + 20 * k, y - 106 * k), (x + 58 * k, y - 140 * k)], TINTA, 4)

# ---------- os desenhos (coordenadas locais, centro 0,0, caixa ~ 300 x 260) ----------
def d_intro():
    D = Desenho()
    D.linha([(0, 175), (0, 10)], TINTA, 6)
    D.linha(curva((0, 10), (-40, -40), (-150, -110)), TINTA, 6); D.linha(curva((0, 10), (40, -40), (150, -110)), TINTA, 6)
    D.linha([(-150, -110), (-150, -170)], TINTA, 5); D.mancha([(-200, -200), (-100, -200), (-90, -175), (-200, -170)], AZUL)
    D.linha([(-200, -200), (-100, -200), (-90, -185), (-100, -170), (-200, -170), (-200, -200)], TINTA, 4)
    D.linha([(150, -110), (150, -170)], TINTA, 5); D.mancha([(100, -200), (200, -200), (200, -170), (100, -170), (90, -185)], TERRA)
    D.linha([(200, -200), (100, -200), (90, -185), (100, -170), (200, -170), (200, -200)], TINTA, 4)
    pessoa(D, 0, 250, MOSTARDA, 0.95)
    return D
def d_lancado():
    D = Desenho()
    D.mancha([(-70, 20), (10, 20), (10, -50), (-70, -50)], MOSTARDA)
    D.linha([(-70, 20), (-70, -50), (-30, -88), (10, -50), (10, 20), (-70, 20)], TINTA, 5); D.linha([(-38, 20), (-38, -12), (-22, -12), (-22, 20)], TINTA, 4)
    D.mancha([(40, -80), (110, -80), (110, -20), (40, -20)], (255, 255, 255))
    D.linha([(40, -80), (110, -80), (110, -20), (40, -20), (40, -80)], TINTA, 4); D.linha([(40, -64), (110, -64)], TERRA, 6)
    for i in range(3):
        for j in range(2): D.linha([(52 + i * 20, -50 + j * 16), (58 + i * 20, -50 + j * 16)], TINTA, 3)
    D.linha(circulo(-110, -70, 30, 26), AZUL, 4); D.linha([(-140, -70), (-80, -70)], AZUL, 3); D.linha(curva((-110, -100), (-128, -70), (-110, -40)), AZUL, 3)
    pessoa(D, -40, 120, AZUL, 0.62); pessoa(D, 20, 120, TERRA, 0.7, cabelo=(90, 60, 40)); pessoa(D, 75, 120, SALVIA, 0.45)
    D.linha([(-130, 122), (130, 122)], TINTA, 4)
    return D
def d_impessoal():
    D = Desenho()
    cores = [AZUL, TERRA, SALVIA, LILAS, MOSTARDA]
    for i, (x, h) in enumerate([(-100, 0.5), (-50, 0.56), (0, 0.6), (50, 0.56), (100, 0.5)]):
        pessoa(D, x, 125, cores[i], h)
    for (x, y, w, txt) in [(-95, -95, 92, 1), (5, -120, 92, 2), (100, -85, 82, 3)]:
        D.mancha([(x - w / 2, y - 26), (x + w / 2, y - 26), (x + w / 2, y + 22), (x - w / 2, y + 22)], (255, 255, 255))
        D.linha([(x - w / 2, y - 26), (x + w / 2, y - 26), (x + w / 2, y + 22), (x + 6, y + 22), (x - 4, y + 40), (x - 8, y + 22), (x - w / 2, y + 22), (x - w / 2, y - 26)], TINTA, 3)
    return D
def d_angustia():
    D = Desenho()
    D.linha(curva((-140, 120), (-60, 70), (-20, 20)), TINTA, 6)
    for i in range(7):
        x0 = -10 + i * 16; y0 = 10 - i * 14 + (i % 2) * 6; D.linha([(x0, y0), (x0 + 6 + (7 - i), y0 - 4)], TINTA, max(2, 6 - i // 2))
    pessoa(D, -110, 118, LILAS, 0.62)
    D.linha(arco(70, -70, 40, math.pi * 1.05, math.pi * 2.25, 20) + [(70, -10), (70, 10)], TERRA, 9)
    D.linha([(70, 34), (71, 40)], TERRA, 11)
    return D
def d_chamado():
    D = Desenho()
    pessoa(D, -30, 125, SALVIA, 0.78)
    for r in (40, 64, 88): D.linha(arco(-30, -2, r, -0.55, 0.55, 12), AZUL, 4)
    D.linha([(-42, -19), (-40, -17)], TINTA, 6); D.linha([(-20, -19), (-18, -17)], TINTA, 6)
    D.mancha(circulo(105, -60, 26, 20), MOSTARDA); D.linha(circulo(105, -60, 26, 22), TINTA, 3)
    for a in range(8): D.linha([(105 + 34 * math.cos(a * 0.785), -60 + 34 * math.sin(a * 0.785)), (105 + 46 * math.cos(a * 0.785), -60 + 46 * math.sin(a * 0.785))], MOSTARDA, 3)
    return D
def d_autentica():
    D = Desenho()
    for (fx, fy), cor in zip([(-150, -50), (-70, -105), (30, -112), (115, -55)], [AZUL, SALVIA, MOSTARDA, TERRA]):
        D.linha(curva((0, 0), (fx * 0.3, -20), (fx, fy - 30)), cor, 6)
    pessoa(D, 0, 130, TERRA, 0.75, bracos='abertos')
    return D

# ---------- textos (roteiro aprovado no planejamento) ----------
NOS = [  # (nome, rótulo, cor, desenho, descrição curta para o mapa do feed)
    ('lancado', 'O estar-lançado', AZUL, d_lancado(), 'Não escolhemos nossas circunstâncias iniciais.'),
    ('impessoal', 'A impessoalidade', TERRA, d_impessoal(), 'Vivemos segundo o que se espera de nós.'),
    ('angustia', 'A angústia', LILAS, d_angustia(), 'O que parecia familiar pode perder sua evidência.'),
    ('chamado', 'O chamado da consciência', SALVIA, d_chamado(), 'Assumir as próprias possibilidades.'),
    ('autentica', 'A autenticidade', MOSTARDA, d_autentica(), 'Assumir a própria existência.'),
]
CENAS = [  # (início, fim, texto da tela, nó que se desenha, palavra destacada)
    (0, 4, 'Você está vivendo a sua própria vida?', None, 'sua própria vida?'),
    (4, 10, 'O estar-lançado: não escolhemos nossas circunstâncias iniciais.', 0, 'O estar-lançado:'),
    (10, 17, 'A impessoalidade: vivemos segundo o que se espera de nós.', 1, 'A impessoalidade:'),
    (17, 24, 'A angústia: o que parecia familiar pode perder sua evidência.', 2, 'A angústia:'),
    (24, 31, 'O chamado da consciência: assumir as próprias possibilidades.', 3, 'O chamado da consciência:'),
    (31, 39, 'A autenticidade: assumir a própria existência.', 4, 'A autenticidade:'),
    (39, 44, 'Quanto da sua vida foi realmente escolhido por você?', None, 'escolhido por você?'),
]
DUR = 44
CREDITO = 'Inspirado em Heidegger, Ser e Tempo (1927), §§ 27, 40 e 54 a 60'

def quebra(txt, f, larg):
    out, cur = [], ''
    for p in txt.split():
        t = (cur + ' ' + p).strip()
        if f.getlength(t) <= larg: cur = t
        else: out.append(cur); cur = p
    return out + [cur]
def bloco_texto(d, txt, destaque, cor_dest, cx, y0, f, larg, alt):
    """Escreve centralizado; as palavras do destaque saem coloridas."""
    linhas = quebra(txt, f, larg); dest = set(destaque.split())
    for i, l in enumerate(linhas):
        assert f.getlength(l) <= larg, l
        x = cx - f.getlength(l) / 2; y = y0 + i * alt
        for p in l.split(' '):
            d.text((x, y), p, font=f, fill=cor_dest if p in dest else TINTA); x += f.getlength(p + ' ')
    return len(linhas)
def seta(d, a, b, prog, cor=TINTA, curvar=60):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); nx, ny = b[1] - a[1], a[0] - b[0]; n = math.hypot(nx, ny) or 1
    pts = tremor(curva(a, (m[0] + nx / n * curvar, m[1] + ny / n * curvar), b, 30), 1.2, 3)
    k = max(2, int(len(pts) * cl(prog)))
    for i in range(0, k - 1, 2): d.line(pts[i:i + 2], fill=cor, width=4)   # tracejada
    if prog >= 1:
        p, q = pts[-4], pts[-1]; ang = math.atan2(q[1] - p[1], q[0] - p[0])
        for s in (2.6, -2.6): d.line([q, (q[0] + 26 * math.cos(ang + s), q[1] + 26 * math.sin(ang + s))], fill=cor, width=4)
def assinatura(d, cx, y, W):
    f = F_TIT(30); txt = '  '.join('MENTE MULHER ESTOICA'.split()); esp = 6
    larg = sum(f.getlength(c) + esp for c in txt) - esp
    d.rounded_rectangle((cx - larg / 2 - 34, y - 30, cx + larg / 2 + 34, y + 30), radius=30, fill=(14, 13, 12))
    x = cx - larg / 2
    for c in txt: d.text((x, y), c, font=f, fill=(245, 241, 233), anchor='lm'); x += f.getlength(c) + esp
def cabecalho(d, W, y):
    f = F_TIT(34); txt = 'O DESPERTAR DA CONSCIÊNCIA'; esp = 5
    larg = sum(f.getlength(c) + esp for c in txt) - esp; x = W / 2 - larg / 2
    for c in txt: d.text((x, y), c, font=f, fill=TINTA, anchor='lm'); x += f.getlength(c) + esp
    d.text((W / 2, y + 52), 'Episódio 1 · Heidegger', font=F_MAO(46), fill=AZUL, anchor='mm')

# ---------- Reels 9:16 ----------
W, H = 1080, 1920
POS = [(260, 720), (810, 760), (260, 1100), (810, 1140), (540, 1440)]
SETAS = [None, ((420, 690), (640, 705), -50), ((690, 945), (430, 1010), 40), ((440, 1150), (640, 1140), 40), ((640, 1300), (612, 1372), 15)]
ESC = 1.15
def rotulo(d, i, x, y, alpha=1.0):
    nome, rot, cor = NOS[i][0], NOS[i][1], NOS[i][2]
    f = F_MAO(48 if len(rot) < 20 else 42)
    c = tuple(int(PAPEL[k] + (cor[k] * 0.8 - PAPEL[k]) * alpha) for k in range(3))
    d.text((x, y + 140 * ESC), rot, font=f, fill=c, anchor='mm')
def quadro(t):
    im = Image.new('RGB', (W, H), PAPEL); d = ImageDraw.Draw(im)
    cabecalho(d, W, 120)
    cena = next(c for c in CENAS if c[0] <= t < c[1]) if t < DUR else CENAS[-1]
    # texto da cena (visível desde o quadro zero)
    f = F_TIT(64 if cena[3] is None else 56); alt = 76 if cena[3] is None else 68
    cor_d = escuro(AZUL if cena[3] is None else NOS[cena[3]][2])
    n = bloco_texto(d, cena[2], cena[4], cor_d, W / 2, 230, f, W - 2 * 110, alt)
    if cena is CENAS[-1]:
        d.text((W / 2, 230 + n * alt + 30), CREDITO, font=F_TIT(30), fill=CINZA, anchor='mm')
    # abertura: pessoa diante de dois caminhos, desenhada já em movimento e depois some
    if t < 5:
        a = 1 - ease((t - 4.0) / 1.0)
        if a > 0:
            lay = Image.new('RGB', (W, H), PAPEL); dl = ImageDraw.Draw(lay)
            d_intro_desenho.pintar(dl, 0.25 + 0.75 * ease(t / 3.2), 1.6, 540, 930)
            mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rectangle((0, 560, W, 1460), fill=int(255 * a))
            im.paste(lay, (0, 0), mask); d = ImageDraw.Draw(im)
    # mapa
    for c in CENAS:
        i = c[3]
        if i is None or t < c[0]: continue
        dt = t - c[0]
        if i > 0:
            pa, pb, cv = SETAS[i]
            seta(d, pa, pb, ease(dt / 0.9), CINZA, cv)
        x, y = POS[i]
        NOS[i][3].pintar(d, ease((dt - 0.5) / 3.0), ESC, x, y)
        rotulo(d, i, x, y, ease((dt - 2.2) / 0.8))
    assinatura(d, W / 2, 1690, W)
    return im
d_intro_desenho = d_intro()

def video(saida, previas=None):
    if previas:
        for tt in previas: quadro(tt).save(Path(saida).with_name(f'ep1_{tt:05.1f}.png'))
        return
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', str(saida)], stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)): ff.stdin.write(quadro(k / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('ok', saida)

# ---------- mapa estático 4:5 para o feed ----------
def mapa(saida):
    W2, H2 = 1080, 1350
    im = Image.new('RGB', (W2, H2), PAPEL); d = ImageDraw.Draw(im)
    cabecalho(d, W2, 80)
    bloco_texto(d, 'Você está vivendo a sua própria vida?', 'sua própria vida?', escuro(AZUL), W2 / 2, 175, F_TIT(54), W2 - 160, 64)
    pos = [(260, 420), (820, 440), (260, 720), (820, 740), (540, 1000)]; e = 0.72
    for pa, pb, cv in [((390, 420), (610, 405), -40), ((690, 520), (420, 650), 40), ((400, 735), (630, 725), 40), ((690, 700), (600, 945), 60)]:
        seta(d, pa, pb, 1, CINZA, cv)
    fd = F_TIT(26)
    for i, (x, y) in enumerate(pos):
        NOS[i][3].pintar(d, 1, e, x, y)
        rot, cor, desc = NOS[i][1], NOS[i][2], NOS[i][4]
        d.text((x, y + 108), rot, font=F_MAO(40 if len(rot) < 20 else 36), fill=tuple(int(c * 0.8) for c in cor), anchor='mm')
        for k, l in enumerate(quebra(desc, fd, 470)):
            assert fd.getlength(l) <= 470; d.text((x, y + 146 + k * 32), l, font=fd, fill=TINTA, anchor='mm')
    d.text((W2 / 2, 1225), 'As setas organizam a leitura. Não são etapas obrigatórias.', font=F_TIT(26), fill=CINZA, anchor='mm')
    d.text((W2 / 2, 1258), CREDITO, font=F_TIT(26), fill=CINZA, anchor='mm')
    assinatura(d, W2 / 2, 1305, W2)
    im.save(saida); print('ok', saida)

if __name__ == '__main__':
    modo, saida = sys.argv[1], sys.argv[2]
    if modo == 'mapa': mapa(saida)
    else: video(saida, [float(v) for v in sys.argv[3].split(',')] if len(sys.argv) > 3 else None)
