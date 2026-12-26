"""Reel explicador em desenho (formato de referência TikTok, base 073), visual da página:
fundo preto, traço creme à mão, destaques dourados. Sem áudio: texto na tela com tempo de leitura.
Tema: quem você leva para casa (Marco Aurélio, Meditações, 2.1).
Uso: python3 desenho_quem_leva.py saida.mp4 [t1,t2 para prévias png]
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
CENAS = [(0, 8.09), (8.09, 18.66), (18.66, 30.5), (30.5, 43.83), (43.83, 52.28), (52.28, 55.78)]
T = CENAS[-1][1]
def fase(t, i):
    a, b = CENAS[i]; ent = 1.0 if i == 0 else cl((t - a) / 0.35)
    return (t - a), (ent * cl((b - t) / 0.35) if a <= t < b else 0.0)

def boneco(x, y, s=1.0):
    """Sem cabelo: o colega."""
    hd = (x, y - 330 * s); r = 48 * s; om = (x, hd[1] + r + 40 * s)
    return [arco(hd, r, 0, 2 * math.pi, 70), seg((x, hd[1] + r), (x, y - 140 * s)),
            seg((x, y - 140 * s), (x - 55 * s, y)), seg((x, y - 140 * s), (x + 55 * s, y)),
            seg(om, (x - 60 * s, om[1] + 120 * s)), seg(om, (x + 60 * s, om[1] + 120 * s))]
def etiqueta(d, cx, cy, a, txt='comentário', tam=44):
    f = mao(tam); w = f.getlength(txt)
    c = tuple(int(v * a + 13 * (1 - a)) for v in OURO)
    d.rectangle((cx - w / 2 - 18, cy - 34, cx + w / 2 + 18, cy + 34), fill=c)
    d.text((cx, cy), txt, font=f, fill=(13, 13, 13), anchor='mm')

def cena(d, t):
    # 1. gancho, visível no quadro zero
    lt, a = fase(t, 0)
    if a > 0:
        f = mont(62, 700); y = 300
        for s in ['O mesmo comentário chato.', 'Dois finais diferentes.']:
            w = f.getlength(s); d.rectangle((W / 2 - w / 2 - 24, y - 50, W / 2 + w / 2 + 24, y + 50), fill=OURO)
            texto_c(d, y, s, f, (13, 13, 13)); y += 114
        p = desenhar(d, bonequinha(330, 1350, 'pe', 1.15), 0.8 + 0.2 * cl(lt / 0.6), CREME, 8, 1)
        desenhar(d, boneco(750, 1350, 1.15), 0.8 + 0.2 * cl(lt / 0.6), CREME, 8, 5)
        if lt > 0.8: etiqueta(d, 540, 760 - 20 * math.sin(lt * 2), cl((lt - 0.8) / 0.4))
        if lt > 0.3 + 3.87:  # ela deixa a etiqueta cair no chão
            etiqueta(d, 150, 1320, cl((lt - 0.3 - 3.87) / 0.4), 'esqueci', 36)
        fala(d, [['Duas pessoas ouviram', 'o mesmo comentário chato.'], ['Uma esqueceu', 'ali mesmo, no elevador.']], t, CENAS[0][0] + 0.3, a)
        return p
    # 2. levou pra casa
    lt, a = fase(t, 1)
    if a > 0:
        palavra_topo(d, 'levou pra casa', cl(lt / 0.8), a)
        cama = [seg((200, 1200), (880, 1200)), seg((200, 1200), (200, 1320)), seg((880, 1100), (880, 1320)),
                seg((200, 1110), (880, 1110))]
        p = desenhar(d, cama, cl(lt / 1.0), CREME, 8, 20)
        desenhar(d, [arco((300, 1060), 50, 0, 2 * math.pi, 60)], cl((lt - 0.5) / 0.6), CREME, 8, 22)
        if lt > 1.2:
            nuvem = arco((600, 760), 200, 0, 2 * math.pi, 90, ry=110)
            desenhar(d, [nuvem, arco((400, 930), 22, 0, 2 * math.pi, 30), arco((350, 990), 14, 0, 2 * math.pi, 24)],
                     cl((lt - 1.2) / 0.7), CINZA, 6, 24)
            etiqueta(d, 600, 760, cl((lt - 1.8) / 0.4))
            if lt > 2.2: d.text((440, 1070), 'z z z', font=mao(50), fill=CINZA, anchor='mm')
        fala(d, [['A outra levou', 'o comentário para casa.'], ['Pensou nele no banho,', 'no jantar...'], ['e até na hora', 'de dormir.']], t, CENAS[1][0] + 0.4, a)
        return p
    # 3. Marco Aurélio e o caderno
    lt, a = fase(t, 2)
    if a > 0:
        palavra_topo(d, 'Marco Aurélio', cl(lt / 0.8), a)
        livro = [ret(220, 640, 860, 1180), seg((540, 640), (540, 1180))]
        p = desenhar(d, livro, cl(lt / 1.2), CREME, 9, 30)
        if lt > 1.2:
            desenhar(d, [arco((700, 830), 70, math.pi, 2 * math.pi, 40), seg((610, 830), (790, 830))], cl((lt - 1.2) / 0.5), OURO, 8, 33)
            for k, ang in enumerate((-2.4, -1.9, -1.57, -1.2, -0.7)):
                desenhar(d, [seg((700 + 95 * math.cos(ang), 830 + 95 * math.sin(ang)), (700 + 130 * math.cos(ang), 830 + 130 * math.sin(ang)), 6)],
                         cl((lt - 1.5) / 0.4), OURO, 6, 34 + k)
            texto_c(d, 760, 'lembrete', mao(54), CREME, a * cl((lt - 1.4) / 0.4)) if False else d.text((380, 760), 'lembrete', font=mao(54), fill=CREME, anchor='mm')
        fala(d, [['Marco Aurélio', 'era imperador de Roma.'], ['E também tinha que lidar', 'com gente difícil.'], ['Ele escrevia num caderno,', 'só para ele mesmo.']], t, CENAS[2][0] + 0.4, a)
        return p
    # 4. o lembrete
    lt, a = fase(t, 3)
    if a > 0:
        texto_c(d, 330, 'Todo dia de manhã:', mont(60, 700), CREME, a)
        p = desenhar(d, [ret(170, 470, 910, 1230)], cl(lt / 1.0), CREME, 8, 40)
        f = mao(64)
        for i, s in enumerate(['"Hoje vou encontrar', 'gente ingrata,', 'arrogante,', 'falsa e invejosa."']):
            texto_c(d, 600 + i * 150, s, f, OURO if i else CREME, a * cl((lt - 0.8 - i * 0.6) / 0.4))
        fala(d, [['Parece pessimismo, né?'], ['Mas era preparo.'], ['Assim, ninguém estragava', 'o dia dele por dentro.']], t, CENAS[3][0] + 3.6, a)
        return p
    # 5. quem você leva
    lt, a = fase(t, 4)
    if a > 0:
        palavra_topo(d, 'escolha', cl(lt / 0.8), a)
        casa = [[(620, 1000), (800, 820), (980, 1000)], ret(650, 1000, 950, 1300), ret(760, 1150, 840, 1300)]
        p = desenhar(d, casa, cl(lt / 1.2), CREME, 8, 50)
        desenhar(d, bonequinha(400, 1300, 'pe', 1.0), cl((lt - 0.4) / 1.0), CREME, 8, 55)
        if lt > 1.3:
            etiqueta(d, 220, 1270 + 0 * lt, cl((lt - 1.3) / 0.4))
            desenhar(d, [seg((120, 1305), (330, 1305))], cl((lt - 1.3) / 0.4), CINZA, 5, 58)
        fala(d, [['Você não escolhe', 'quem encontra no dia.'], ['Mas escolhe quem leva', 'para casa.']], t, CENAS[4][0] + 1.2, a)
        texto_c(d, 1790, 'Marco Aurélio, Meditações, 2.1', mont(34, 500), CINZA, a * cl((lt - 1.2 - 3.51) / 0.5))
        return p
    # 6. pedido
    lt, a = fase(t, 5)
    if a > 0:
        f = mont(62, 700)
        texto_c(d, 860, 'Envie para alguém', f, CREME, a)
        texto_c(d, 950, 'que precisa ver isso.', f, CREME, a)
        d.line(tremer(seg((380, 1030), (380 + 320 * cl(lt / 0.8), 1030)), 5, 1.5), fill=OURO, width=8)
        texto_c(d, 1120, '@mente_mulher_estoica', mont(40, 500), OURO, a * cl((lt - 0.5) / 0.5))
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
