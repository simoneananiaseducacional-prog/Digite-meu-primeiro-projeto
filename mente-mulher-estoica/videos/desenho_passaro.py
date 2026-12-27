"""Reel explicador em desenho (formato de referência TikTok, base 073), visual da página:
fundo preto, traço creme à mão, destaques dourados. Sem áudio: texto na tela com tempo de leitura.
Tema: deixar partir, inspirado no sentido de uma música (sem letra na tela). Epicteto, Manual, 11.
Uso: python3 desenho_passaro.py saida.mp4 [t1,t2 para prévias png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS = 1080, 1920, 30
FT = Path(__file__).with_name('fontes')
CREME, OURO, CINZA = (236, 230, 218), (196, 160, 98), (130, 126, 120)
def mont(t, peso):
    f = ImageFont.truetype(str(FT / 'Montserrat.ttf'), t); f.set_variation_by_axes([peso]); return f
def mao(t): return ImageFont.truetype(str(FT / 'GochiHand-Regular.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))

rng = np.random.default_rng(7)
FUNDO = np.clip(np.full((H, W, 3), 13, np.float32) + rng.normal(0, 1.4, (H, W, 1)), 0, 255).astype(np.uint8)

# ---------- traço à mão ----------
def tremer(pts, s, amp=1.6):
    g = np.random.default_rng(s); f1, f2 = g.uniform(0, 6, 2)
    return [(x + amp * math.sin(i * 0.23 + f1), y + amp * math.cos(i * 0.19 + f2)) for i, (x, y) in enumerate(pts)]
def seg(a, b, n=24): return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
def arco(c, r, a0, a1, n=60, ry=None):
    ry = ry or r; return [(c[0] + r * math.cos(a0 + (a1 - a0) * i / n), c[1] + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def ret(x0, y0, x1, y1): return seg((x0, y0), (x1, y0)) + seg((x1, y0), (x1, y1))[1:] + seg((x1, y1), (x0, y1))[1:] + seg((x0, y1), (x0, y0))[1:]
def coracao(cx, cy, s):
    return [(cx + s * 16 * math.sin(t) ** 3 / 16, cy - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16)
            for t in np.linspace(0, 2 * math.pi, 90)]

def bonequinha(x, y, pose='pe', s=1.0):
    """x,y = pés. Cabelo comprido para ser a nossa personagem."""
    hd = (x, y - 330 * s); r = 48 * s
    L = [arco(hd, r, 0, 2 * math.pi, 70),
         [(hd[0] - r * 0.9, hd[1] - r * 0.5), (hd[0] - r * 1.15, hd[1] + r * 0.6), (hd[0] - r * 1.05, hd[1] + r * 1.7)],
         [(hd[0] + r * 0.9, hd[1] - r * 0.5), (hd[0] + r * 1.15, hd[1] + r * 0.6), (hd[0] + r * 1.05, hd[1] + r * 1.7)],
         seg((x, hd[1] + r), (x, y - 140 * s))]
    L += [seg((x, y - 140 * s), (x - 55 * s, y)), seg((x, y - 140 * s), (x + 55 * s, y))]
    ombro = (x, hd[1] + r + 40 * s)
    if pose == 'celular':   # braço dobrado segurando o celular na frente
        L += [seg(ombro, (x + 70 * s, ombro[1] + 60 * s)), seg((x + 70 * s, ombro[1] + 60 * s), (x + 95 * s, ombro[1] - 10 * s)),
              seg(ombro, (x - 60 * s, ombro[1] + 120 * s))]
    elif pose == 'respira':  # braços abertos, leves
        L += [seg(ombro, (x - 95 * s, ombro[1] + 70 * s)), seg(ombro, (x + 95 * s, ombro[1] + 70 * s))]
    else:
        L += [seg(ombro, (x - 60 * s, ombro[1] + 120 * s)), seg(ombro, (x + 60 * s, ombro[1] + 120 * s))]
    return L

def desenhar(d, linhas, frac, cor, larg, semente):
    """Revela as linhas em ordem, como alguém desenhando. Devolve a ponta da caneta."""
    tot = sum(len(l) for l in linhas); k = int(tot * frac); ponta = None
    for i, l in enumerate(linhas):
        if k <= 0: break
        n = min(len(l), k); p = tremer(l[:n], semente + i)
        if n >= 2: d.line(p, fill=cor, width=larg, joint='curve')
        if n < len(l): ponta = p[-1]
        k -= n
    return ponta

# ---------- texto ----------
def texto_c(d, cy, s, f, cor, a=1.0):
    c = tuple(int(v * a + 13 * (1 - a)) for v in cor); d.text((W / 2, cy), s, font=f, fill=c, anchor='mm')
def palavra_topo(d, s, p, a):
    f = mont(70, 700); texto_c(d, 330, s, f, CREME, a)
    w = f.getlength(s); x0 = W / 2 - w / 2 - 10
    if p > 0: d.line(tremer(seg((x0, 385), (x0 + (w + 20) * p, 385)), 3, 1.5), fill=OURO, width=9)
def legenda(d, linhas, t, t0, a):
    f = mont(54, 500)
    for i, s in enumerate(linhas):
        texto_c(d, 1560 + i * 74, s, f, CREME, a * cl((t - t0 - i * 0.5) / 0.4))

def dur(fr): return 1.8 + 0.045 * len(' '.join(fr))
def fala(d, frases, t, t0, a):
    """Mostra uma frase por vez, como legenda de narração."""
    f = mont(58, 600); x = t0
    for fr in frases:
        dd = dur(fr)
        if x <= t < x + dd:
            k = cl((t - x) / 0.25) * cl((x + dd - t) / 0.25) * a
            for i, s in enumerate(fr): texto_c(d, 1560 + i * 80, s, f, CREME, k)
        x += dd
    return x
# ---------- cenas ----------
F = {0: [['Você cuidou.'], ['Deu carinho,', 'deu tempo, deu espaço.']],
     1: [['Um dia,', 'ele foi embora.']],
     2: [['Não controlamos', 'quem parte.']],
     3: [['Epicteto ensinava', 'que tudo o que amamos', 'é emprestado.']],
     4: [['Podemos escolher', 'como seguir.']]}
PRE = {0: 0.6, 1: 1.6, 2: 0.8, 3: 2.4, 4: 1.4}
CENAS = []; _t = 0.0
for _i in range(5):
    _L = PRE[_i] + sum(dur(x) for x in F[_i]) + (2.0 if _i == 4 else 0.6); CENAS.append((_t, _t + _L)); _t += _L
CENAS.append((_t, _t + 3.8)); T = CENAS[-1][1]
def fase(t, i):
    a, b = CENAS[i]; ent = 1.0 if i == 0 else cl((t - a) / 0.35)
    return (t - a), (ent * cl((b - t) / 0.35) if a <= t < b else 0.0)

def passaro(d, x, y, s, asa, cor=OURO, larg=6):
    """Pardal de traço: corpo, cabeça, bico, rabo e asa que bate (asa de -1 a 1)."""
    corpo = arco((x, y), 48 * s, 0, 2 * math.pi, 50, ry=30 * s)
    cab = arco((x + 46 * s, y - 26 * s), 20 * s, 0, 2 * math.pi, 30)
    bico = [(x + 64 * s, y - 30 * s), (x + 84 * s, y - 24 * s), (x + 64 * s, y - 18 * s)]
    rabo = [(x - 46 * s, y - 4 * s), (x - 92 * s, y - 20 * s), (x - 86 * s, y + 8 * s), (x - 46 * s, y + 8 * s)]
    ang = asa * 1.0
    asa_l = [(x - 10 * s, y - 10 * s), (x - 30 * s, y - 10 * s - 70 * s * math.cos(ang)), (x + 20 * s, y - 14 * s)]
    for l in (corpo, cab, bico, rabo, asa_l): d.line(tremer(l, 3, 1.0), fill=cor, width=larg, joint='curve')
    d.ellipse((x + 50 * s - 4, y - 32 * s - 4, x + 50 * s + 4, y - 32 * s + 4), fill=cor)

def mao_aberta(x, y, s=1.0):
    palma = arco((x, y), 120 * s, 0.1, math.pi - 0.1, 50, ry=60 * s)
    dedos = [seg((x - 120 * s + k * 60 * s, y + 10 * s), (x - 140 * s + k * 66 * s, y - 70 * s), 10) for k in range(4)]
    pulso = [seg((x - 70 * s, y + 55 * s), (x - 80 * s, y + 260 * s)), seg((x + 70 * s, y + 55 * s), (x + 80 * s, y + 260 * s))]
    return [palma] + dedos + pulso

def cena(d, t):
    # 1. gancho no quadro zero + pássaro na mão
    lt, a = fase(t, 0)
    if a > 0:
        f = mont(60, 700); y = 290
        for s in ['O que fazer quando', 'alguém que você ama', 'vai embora?']:
            w = f.getlength(s); d.rectangle((W / 2 - w / 2 - 24, y - 48, W / 2 + w / 2 + 24, y + 48), fill=OURO)
            texto_c(d, y, s, f, (13, 13, 13)); y += 106
        p = desenhar(d, bonequinha(400, 1420, 'respira', 1.4), 0.92 + 0.08 * cl(lt / 0.6), CREME, 8, 1)
        passaro(d, 600, 1126 - 6 * abs(math.sin(lt * 2)), 1.5, 0.3 * math.sin(lt * 3))
        if lt > 2.6: desenhar(d, [coracao(520, 860, 60 * (1 + 0.06 * math.sin(lt * 6)))], cl((lt - 2.6) / 0.6), OURO, 6, 3)
        fala(d, F[0], t, CENAS[0][0] + PRE[0], a)
        return p
    # 2. a janela se abre e ele voa
    lt, a = fase(t, 1)
    if a > 0:
        jan = [ret(300, 600, 780, 1200), seg((540, 600), (540, 1200)), seg((300, 900), (780, 900))]
        p = desenhar(d, jan, cl(lt / 1.0), CREME, 8, 20)
        k = cl((lt - 1.2) / 2.6)
        bx = 540 + 420 * k; by = 980 - 560 * k - 120 * math.sin(k * math.pi)
        passaro(d, bx, by, 1.6 - 0.8 * k, math.sin(lt * 12) if k > 0 else 0.2)
        fala(d, F[1], t, CENAS[1][0] + PRE[1], a)
        return p
    # 3. chuva
    lt, a = fase(t, 2)
    if a > 0:
        p = desenhar(d, bonequinha(540, 1400, 'pe', 1.3), cl(lt / 1.2), CREME, 8, 30)
        g = np.random.default_rng(4)
        for k in range(40):
            x = g.uniform(80, 1000); y0 = (g.uniform(0, 900) + lt * 520) % 900 + 450
            d.line([(x, y0), (x - 8, y0 + 34)], fill=CINZA, width=3)
        fala(d, F[2], t, CENAS[2][0] + PRE[2], a)
        return p
    # 4. Epicteto
    lt, a = fase(t, 3)
    if a > 0:
        palavra_topo(d, 'Epicteto', cl(lt / 0.8), a)
        texto_c(d, 760, 'Nunca diga: "perdi".', mao(100), CREME, a * cl((lt - 0.6) / 0.5))
        texto_c(d, 950, 'Diga: "devolvi".', mao(116), OURO, a * cl((lt - 1.4) / 0.5))
        p = desenhar(d, [seg((260, 1050), (820, 1050))], cl((lt - 1.8) / 0.5), OURO, 8, 41)
        fala(d, F[3], t, CENAS[3][0] + PRE[3], a)
        return p
    # 5. a porta e o pôr do sol
    lt, a = fase(t, 4)
    if a > 0:
        porta = [ret(560, 700, 900, 1380), [(560, 700), (480, 760), (480, 1330), (560, 1380)]]
        p = desenhar(d, porta, cl(lt / 1.0), CREME, 8, 50)
        sol = arco((730, 1150), 110, math.pi, 2 * math.pi, 40)
        desenhar(d, [sol, seg((600, 1150), (860, 1150))], cl((lt - 0.8) / 0.6), OURO, 8, 52)
        for k, ang in enumerate((-2.6, -2.1, -1.57, -1.0, -0.5)):
            desenhar(d, [seg((730 + 135 * math.cos(ang), 1150 + 135 * math.sin(ang)), (730 + 175 * math.cos(ang), 1150 + 175 * math.sin(ang)), 6)],
                     cl((lt - 1.2) / 0.4), OURO, 6, 53 + k)
        desenhar(d, bonequinha(330, 1380, 'respira', 1.0), cl((lt - 0.3) / 1.0), CREME, 8, 58)
        passaro(d, 860, 520 - 20 * math.sin(lt), 0.55, math.sin(lt * 10))
        fala(d, F[4], t, CENAS[4][0] + PRE[4], a)
        texto_c(d, 1790, 'Epicteto, Manual, 11', mont(34, 500), CINZA, a * cl((lt - PRE[4] - dur(F[4][0])) / 0.5))
        return p
    # 6. pedido
    lt, a = fase(t, 5)
    if a > 0:
        f = mont(60, 700)
        texto_c(d, 820, 'Envie para alguém', f, CREME, a)
        texto_c(d, 905, 'que está deixando', f, CREME, a)
        texto_c(d, 990, 'alguém partir.', f, CREME, a)
        d.line(tremer(seg((380, 1070), (380 + 320 * cl(lt / 0.8), 1070)), 5, 1.5), fill=OURO, width=8)
        texto_c(d, 1160, '@mente_mulher_estoica', mont(40, 500), OURO, a * cl((lt - 0.5) / 0.5))
    return None

def quadro(t):
    im = Image.fromarray(FUNDO).convert('RGB'); d = ImageDraw.Draw(im)
    p = cena(d, t)
    if p: d.ellipse((p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8), fill=OURO)
    return np.asarray(im)

saida = Path(sys.argv[1])
if len(sys.argv) > 2:
    for s in sys.argv[2].split(','):
        Image.fromarray(quadro(float(s))).save(saida.with_name(f'previa_{s}.png'))
    sys.exit()
ff = midia.gravador(saida, estatico=False)
for k in range(int(T * FPS)): ff.stdin.write(quadro(k / FPS).tobytes())
ff.stdin.close(); ff.wait(); print('ok', saida)
