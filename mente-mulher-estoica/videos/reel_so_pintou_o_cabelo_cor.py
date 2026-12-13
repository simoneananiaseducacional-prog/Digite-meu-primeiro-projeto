"""Reel "Ela só pintou o cabelo" v3, colorido e em fundo claro (aprovado pela Simone em 13/12/2026).
Diálogo da Simone + narração condensada em telas. Desenho em código, sem IA.
Roteiro: roteiros/2026-12-13-reel-ela-so-pintou-o-cabelo.md (seção v3).
Uso: python3 reel_so_pintou_o_cabelo_cor.py saida.mp4 [capa.png] [t1,t2,... para prévia]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia, personagens as P
from personagens import expressao, _corpo
from PIL import Image, ImageDraw
from pathlib import Path

W, H, FPS = 1080, 1920, 30
FUNDO = (242, 235, 221); TINTA = (40, 30, 30); OURO = (182, 138, 76); VINHO = (91, 23, 36)
PELE = (236, 204, 176); TRACO = (70, 48, 44); LOIRO = (232, 200, 128); VESTIDO = (168, 52, 74)
CAMISA = (64, 128, 150); CALCA = (52, 58, 72); CAB_F = (48, 40, 38); BOCHECHA = (240, 160, 150)
K = 1.6; SW, SH = int(W / K), int(H / K); CHAO = 900
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.5): return estilo.suavizar(cl((t - t0) / d))

# cenas: (início, tipo, texto)
CENAS = [
    (0.0, 'd1', None),
    (3.0, 'fala', ('FILHO', 'Nossa, mãe! Ficou lindo seu cabelo!')),
    (6.0, 'fala', ('MÃE', 'Ai, meu filho… Quero só ver o que sua avó vai falar quando me vir assim.')),
    (10.0, 'fala', ('FILHO', 'Mas, mãe… Você gostou?')),
    (13.0, 'silencio', None),
    (15.0, 'n', 'Quantas pessoas chegam aos 50, 60, 70 anos ainda sentindo que precisam de permissão para viver?'),
    (18.5, 'n', 'Deixam de estudar, viajar, amar e sonhar por medo de desagradar.'),
    (21.5, 'n', 'Algumas nem percebem. Outras percebem, sofrem, querem mudar… e não conseguem.'),
    (24.5, 'n', 'Não é falta de coragem. Pode estar associado a experiências familiares, controle psicológico, cultura e até genética. Nada disso determina o futuro.'),
    (29.0, 'n', 'Romper esses padrões é possível, mas pode exigir tempo, apoio e acompanhamento psicológico.'),
    (32.0, 'n', 'O estoicismo nos lembra: a vida é finita.'),
    (34.5, 'final', 'Você pode amar seus pais, respeitar sua história e, ainda assim, construir a sua própria vida.'),
    (38.0, 'cta', 'Manda para quem ainda pede permissão para viver.'),
]
T = 40.5

def rosto(d, hx, hy, r=36):
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=PELE, outline=TRACO, width=4)

def mae(d, x, y, emo, braco=0.3, lado=1, baixa=0.0, t=0.0):
    hy = y - 240 + 14 * baixa; hx = x + lado * 6 * baixa
    P.CABELO = LOIRO; P.DOURADO = LOIRO
    P._cabelo_liso(d, hx, hy, 1, 62, t)
    _corpo(d, x, y, PELE, 1, 0, braco, 0, lado, w=7)
    d.polygon([(x - 24, y - 200), (x + 24, y - 200), (x + 56, y - 40), (x - 56, y - 40)], fill=VESTIDO, outline=TRACO)
    rosto(d, hx, hy)
    d.chord((hx - 36, hy - 36, hx + 36, hy + 36), 200, 340, fill=LOIRO, outline=TRACO, width=3)
    oy = hy - 2 + 6 * baixa
    for s in (-1, 1):
        d.ellipse((hx + s * 13 - 11, oy - 10, hx + s * 13 + 11, oy + 10), outline=TRACO, width=3)
        d.ellipse((hx + s * 13 - 3, oy - 3, hx + s * 13 + 3, oy + 3), fill=TRACO)
    d.ellipse((hx - 30, hy + 8, hx - 18, hy + 16), fill=BOCHECHA); d.ellipse((hx + 18, hy + 8, hx + 30, hy + 16), fill=BOCHECHA)
    expressao(d, hx, hy + 4 * baixa, TRACO, 1, **emo)

def filho(d, x, y, emo, braco=0.3):
    hy = y - 250
    _corpo(d, x, y - 10, PELE, 1, 0, braco, 0, -1, w=7)
    d.rectangle((x - 30, hy + 40, x + 30, y - 100), fill=CAMISA, outline=TRACO, width=2)
    d.polygon([(x - 30, y - 100), (x + 30, y - 100), (x + 36, y - 10), (x + 8, y - 10), (x, y - 60), (x - 8, y - 10), (x - 36, y - 10)], fill=CALCA)
    rosto(d, x, hy)
    d.chord((x - 38, hy - 40, x + 38, hy + 30), 195, 345, fill=CAB_F)
    for s in (-1, 1): d.ellipse((x + s * 12 - 4, hy - 6, x + s * 12 + 4, hy + 2), fill=TRACO)
    expressao(d, x, hy, TRACO, 1, **emo)

def espelho(d):
    d.rounded_rectangle((60, 480, 220, 860), radius=76, outline=OURO, width=6)
    d.line([(100, 540), (130, 520)], fill=OURO + (120,), width=3)

def bloco(dt, texto, y, tam, cor, a, italico=False, larg=880):
    if a <= 0.01: return
    f = estilo.serifa_italica(tam, 500) if italico else estilo.serifa(tam, 500)
    fn = estilo.sem_serifa(int(tam * 0.78), 500)          # números em Montserrat (regra da página)
    def fo(pal): return fn if any(c.isdigit() for c in pal) else f
    esp = dt.textlength(' ', font=f)
    for l in estilo.quebrar_linhas(texto, f, larg):
        pals = l.split(' '); w = sum(dt.textlength(q, font=fo(q)) for q in pals) + esp * (len(pals) - 1)
        x = (W - w) / 2
        for q in pals:
            dy = tam * 0.14 if fo(q) is fn else 0
            dt.text((x, y + dy), q, font=fo(q), fill=cor + (int(255 * a),)); x += dt.textlength(q, font=fo(q)) + esp
        y += tam * 1.3

def cena_atual(t):
    for i in range(len(CENAS) - 1, -1, -1):
        if t >= CENAS[i][0]: return i
    return 0

def quadro(t):
    img = Image.new('RGBA', (W, H), FUNDO + (255,))
    cena = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(cena, 'RGBA')
    top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(top)
    i = cena_atual(t); t0, tipo, txt = CENAS[i]
    fim = CENAS[i + 1][0] if i + 1 < len(CENAS) else T
    a = ap(t, t0, 0.35) * (1 - ap(t, fim - 0.3, 0.3)) if i > 0 else 1 - ap(t, fim - 0.3, 0.3)
    espelho(d)
    d.ellipse((90, 870, 560, 915), fill=(0, 0, 0, 30))
    xm = 300
    # mãe
    if i == 0:
        mae(d, xm, CHAO, {'sorriso': 1}, braco=0.55 + 0.35 * math.sin(t * 3.2), lado=-1 if t < 1.6 else 1, t=t)
        bloco(dt, 'Ela só pintou o cabelo.', 300, 80, TINTA, 1.0)
    elif i <= 3:
        if i == 1: emo, bx = {'sorriso': 1}, 0.0
        elif i == 2:
            p = ap(t, t0 + 0.6, 1.4); emo, bx = {'sorriso': 1 - p, 'triste': 0.7 * p}, 0.6 * p
        else: emo, bx = {'triste': 0.5}, 0.4
        mae(d, xm, CHAO, emo, braco=0.1, lado=1, baixa=bx, t=t)
        entra = ap(t, 3.0, 1.0)
        filho(d, 680 + (480 - 680) * entra, CHAO, {'sorriso': 1} if i == 1 else {'sorriso': 0.1, 'triste': 0.2}, braco=0.6 if i == 1 else 0.25)
        quem, frase = txt
        f2 = estilo.sem_serifa(34, 600); w = dt.textlength(quem, font=f2)
        dt.text(((W - w) / 2, 1480), quem, font=f2, fill=OURO + (int(255 * a),))
        bloco(dt, frase, 1540, 62, TINTA, a, italico=True, larg=900)
    elif tipo == 'silencio':
        mae(d, xm, CHAO, {'triste': 0.6}, braco=0.0, lado=-1, baixa=1.0, t=t)
        filho(d, 480, CHAO, {'triste': 0.2}, braco=0.0)
    elif tipo == 'n':
        mae(d, xm, CHAO, {'triste': 0.45}, braco=0.0, lado=-1, baixa=0.8, t=t)
        bloco(dt, txt, 280, 66, TINTA, a)
        if 'finita' in txt:
            bloco(dt, 'Marco Aurélio, Meditações, 4.17', 520, 46, OURO, a, italico=True)
    elif tipo == 'final':
        p = ap(t, t0 + 0.5, 1.2)
        mae(d, xm, CHAO, {'sorriso': p, 'triste': 0.4 * (1 - p)}, braco=0.9 * p, lado=-1, baixa=0.8 * (1 - p), t=t)
        bloco(dt, txt, 280, 66, TINTA, a)
    else:  # cta
        mae(d, xm, CHAO, {'sorriso': 1}, braco=0.6, lado=1, t=t)
        bloco(dt, txt, 320, 72, VINHO, ap(t, t0, 0.4))
    img.alpha_composite(cena.resize((W, H), Image.LANCZOS))
    img.alpha_composite(top)
    dd = ImageDraw.Draw(img, 'RGBA')
    estilo.texto_espacado(dd, (W / 2, 1780), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (120, 105, 95, 220), 6)
    return img.convert('RGB')

if __name__ == '__main__':
    saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else None
    if capa: quadro(8.8).save(capa)
    if len(sys.argv) > 3:
        for tt in sys.argv[3].split(','): quadro(float(tt)).save(saida.with_name(f'c_{tt}.png'))
        sys.exit()
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for k in range(int(T * FPS)):
        t = k / FPS
        fr = np.asarray(quadro(t), np.float32)
        ff.stdin.write(estilo.para_bytes(fr))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
