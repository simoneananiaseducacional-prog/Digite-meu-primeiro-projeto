"""Reel explicador em desenho (formato de referência TikTok, base 073), visual da página:
fundo preto, traço creme à mão, destaques dourados. Sem áudio: texto na tela com tempo de leitura.
Tema: propatheia, o primeiro susto (Sêneca, Sobre a ira, 2.2 a 2.4).
Uso: python3 desenho_propatheia.py saida.mp4 [t1,t2 para prévias png]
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

# ---------- cenas ----------
CENAS = [  # (início, fim)
    (0.0, 5.5), (5.5, 11.0), (11.0, 16.5), (16.5, 21.5), (21.5, 27.5), (27.5, 31.0)]
T = CENAS[-1][1]
def fase(t, i):
    a, b = CENAS[i]; ent = 1.0 if i == 0 else cl((t - a) / 0.35)
    return (t - a), (ent * cl((b - t) / 0.35) if a <= t < b else 0.0)

CEL = ret(640, 860, 750, 1040)
RAIO = [[(800, 780), (850, 860), (815, 866), (875, 960)], [(880, 990), (930, 1060), (900, 1066), (950, 1140)]]
def cena(d, t):
    # 1. gancho: visível no quadro zero
    lt, a = fase(t, 0)
    if a > 0:
        f = mont(76, 700); y = 300
        for s in ['Ele mandou mensagem.', 'E você gelou.']:
            w = f.getlength(s); d.rectangle((W / 2 - w / 2 - 26, y - 52, W / 2 + w / 2 + 26, y + 52), fill=tuple(int(v * a + 13 * (1 - a)) for v in OURO))
            texto_c(d, y, s, f, (13, 13, 13)); y += 118
        p1 = desenhar(d, bonequinha(520, 1400, 'celular', 1.3), 0.55 + 0.45 * cl(lt / 1.2), CREME, 8, 1)
        desenhar(d, [CEL], cl(lt / 1.0), CREME, 7, 9)
        if lt > 1.3: desenhar(d, RAIO, cl((lt - 1.3) / 0.6), OURO, 9, 12)
        legenda(d, ['O coração dispara.', 'A mão esfria.'], t, 2.2, a)
        return p1
    # 2. propatheia
    lt, a = fase(t, 1)
    if a > 0:
        palavra_topo(d, 'propatheia', cl(lt / 0.8), a)
        texto_c(d, 450, 'o primeiro susto', mao(52), OURO, a * cl((lt - 0.6) / 0.5))
        bat = 1 + 0.06 * math.sin(lt * 9) if lt > 1.6 else 1
        pt = desenhar(d, [coracao(540, 960, 280 * bat)], cl(lt / 1.4), OURO, 10, 20)
        if lt > 1.5:
            for k, dx in enumerate((-330, 330)):
                linha = [(540 + dx * 1.15 + 20 * math.sin(i * 0.9) * (1 if dx > 0 else -1), 770 + i * 15) for i in range(26)]
                desenhar(d, [linha], cl((lt - 1.5) / 0.6), CREME, 6, 30 + k)
        legenda(d, ['Os estoicos davam nome', 'a esse primeiro susto.', 'Ninguém escapa dele.'], t, CENAS[1][0] + 1.6, a)
        return pt
    # 3. impulso
    lt, a = fase(t, 2)
    if a > 0:
        palavra_topo(d, 'impulso', cl(lt / 0.8), a)
        cel = ret(390, 620, 690, 1160); tela = [seg((390, 700), (690, 700)), seg((390, 1080), (690, 1080))]
        pt = desenhar(d, [cel] + tela, cl(lt / 1.2), CREME, 8, 40)
        if lt > 1.2:   # balão de resposta sendo digitado
            desenhar(d, [ret(430, 900, 650, 1030)], cl((lt - 1.2) / 0.5), OURO, 7, 44)
            pisca = int(lt * 3) % 4
            for k in range(min(3, pisca)): d.ellipse((480 + k * 55 - 12, 953, 480 + k * 55 + 12, 977), fill=OURO)
            dedo = [(760, 1300), (700, 1150), (660, 1060)]
            desenhar(d, [seg(dedo[0], dedo[1]), seg(dedo[1], dedo[2], 8)], cl((lt - 1.2) / 0.5), CREME, 10, 47)
        legenda(d, ['O problema não é sentir.', 'É responder', 'nesse segundo.'], t, CENAS[2][0] + 1.4, a)
        return pt
    # 4. respira
    lt, a = fase(t, 3)
    if a > 0:
        palavra_topo(d, 'respira', cl(lt / 0.8), a)
        pt = desenhar(d, bonequinha(420, 1400, 'respira', 1.3), cl(lt / 1.3), CREME, 8, 50)
        desenhar(d, [seg((620, 1400), (900, 1400)), ret(720, 1366, 830, 1392)], cl((lt - 0.6) / 0.6), CINZA, 6, 55)
        if lt > 1.4:
            for k in range(3):
                onda = [(560 + i * 10, 840 - k * 80 + 14 * math.sin(i * 0.35 + lt * 2)) for i in range(34)]
                desenhar(d, [onda], cl((lt - 1.4 - k * 0.3) / 0.6), OURO, 6, 60 + k)
        legenda(d, ['Larga o celular.', 'O susto passa.'], t, CENAS[3][0] + 1.4, a)
        return pt
    # 5. escolha
    lt, a = fase(t, 4)
    if a > 0:
        palavra_topo(d, 'escolha', cl(lt / 0.8), a)
        poste = seg((540, 1330), (540, 640))
        p1 = desenhar(d, [poste], cl(lt / 0.6), CREME, 10, 70)
        if lt > 0.6:
            placa1 = [(540, 700), (250, 700), (200, 750), (250, 800), (540, 800), (540, 700)]
            placa2 = [(540, 880), (830, 880), (880, 930), (830, 980), (540, 980), (540, 880)]
            desenhar(d, [[(x, y) for x, y in placa1]], cl((lt - 0.6) / 0.6), CINZA, 7, 71)
            desenhar(d, [[(x, y) for x, y in placa2]], cl((lt - 1.1) / 0.6), OURO, 9, 72)
            d.text((385, 750), 'impulso', font=mao(56), fill=CINZA, anchor='mm') if lt > 1.0 else None
            0 and texto_c(d, 750, 'impulso', mao(56), CINZA, a * cl((lt - 1.0) / 0.4))
            d.text((700, 930), 'calma', font=mao(60), fill=OURO, anchor='mm') if lt > 1.6 else None
            0 and texto_c(d, 930, 'calma', mao(60), OURO, a * cl((lt - 1.6) / 0.4))
        legenda(d, ['Você não escolhe o susto.', 'Escolhe a resposta.'], t, CENAS[4][0] + 1.8, a)
        texto_c(d, 1790, 'Sêneca, Sobre a ira, 2.2', mont(34, 500), CINZA, a * cl((lt - 2.6) / 0.5))
        return p1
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
