"""Reel com bonecos: "Já ouviu um comentário que não era pra você... mas era?"
Quadro zero com ação: ela já entra andando, de vestido, com o gancho visível.
A colega comenta com outra pessoa, de lado. Ela ouve, sorri e segue para a mesa.
Base: Epicteto, Manual, 48 (tradução livre). Legenda: Manual, 42; Discursos, 2.17.1.
Uso: python3 isca.py saida.mp4 [capa.png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia, personagens
from personagens import ela, _corpo, _rosto, _rgba, expressao
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 24.0
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.3): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.25): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None

CHAO, K, CENTRO = 1250, 1.25, (500, 1080)
def tela(x, y): return (W / 2 + (x - CENTRO[0]) * K, 1060 + (y - CENTRO[1]) * K)
X_FALA, X_OUVE, X_MESA = 720, 845, 150
COR_COLEGA, COR_OUVE = (175, 175, 175), (120, 118, 114)
FB = estilo.sem_serifa(40, 600)

def colega(d, x, y, a, lado, t, emo, cor, cabelo=True):
    """Colega em traço cinza; cabelo na altura do queixo, sem marcar gênero."""
    if a <= 0.01: return
    hx, hy = _corpo(d, x, y, cor, a, 0, 0.35 if (emo.get('aberta', 0) > 0 and lado == 1) else 0, 0, lado)
    if cabelo:
        d.chord((hx - 42, hy - 44, hx + 42, hy + 40), 180, 360, fill=(70, 68, 66, int(255 * a)))
        for s in (-1, 1):
            d.polygon([(hx + s * 42, hy - 6), (hx + s * 44, hy + 34), (hx + s * 26, hy + 36), (hx + s * 30, hy)], fill=(70, 68, 66, int(255 * a)))
    _rosto(d, hx, hy, cor, a, 0)
    if not cabelo:
        d.arc((hx - 38, hy - 40, hx + 38, hy + 34), 195, 345, fill=_rgba(cor, a), width=9)
    expressao(d, hx, hy, cor, a, **emo)

def vestido(d, x, y, a, sentada):
    """Vestido evasê sobre o corpo dela (só em pé)."""
    if sentada > 0.5 or a <= 0.01: return
    hy = y - 240
    pts = [(x - 16, hy + 52), (x + 16, hy + 52), (x + 20, y - 120), (x + 62, y - 48), (x - 62, y - 48), (x - 20, y - 120)]
    d.polygon(pts, fill=(120, 92, 48, int(235 * a)), outline=_rgba(personagens.DOURADO, a), width=4)
    d.line([(x - 20, y - 120), (x + 20, y - 120)], fill=_rgba(personagens.DOURADO, a), width=3)

def mesa(d, a):
    if a <= 0.01: return
    c = C + (int(220 * a),)
    d.line([(X_MESA + 70, CHAO - 120), (X_MESA + 230, CHAO - 120)], fill=c, width=6)
    d.line([(X_MESA + 90, CHAO - 120), (X_MESA + 90, CHAO)], fill=c, width=5)
    d.line([(X_MESA + 210, CHAO - 120), (X_MESA + 210, CHAO)], fill=c, width=5)
    d.ellipse((X_MESA + 135, CHAO - 150, X_MESA + 175, CHAO - 122), outline=G + (int(220 * a),), width=4)  # caneca
    d.line([(X_MESA - 40, CHAO - 82), (X_MESA + 40, CHAO - 82)], fill=c, width=5)  # cadeira
    d.line([(X_MESA - 40, CHAO - 82), (X_MESA - 40, CHAO - 200)], fill=c, width=5)
    d.line([(X_MESA - 30, CHAO - 82), (X_MESA - 30, CHAO)], fill=c, width=4)
    d.line([(X_MESA + 30, CHAO - 82), (X_MESA + 30, CHAO)], fill=c, width=4)

def balao(im, cx, cy, s, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w = FB.getlength(s) + 70; h = 92; x0 = min(max(cx - w / 2, 40), W - 40 - w)
    d.rounded_rectangle((x0, cy - h / 2, x0 + w, cy + h / 2), radius=40, fill=(225, 222, 215, 245))
    d.polygon([(cx - 18, cy + h / 2 - 2), (cx + 18, cy + h / 2 - 2), (cx + 6, cy + h / 2 + 34)], fill=(225, 222, 215, 245))
    d.text((x0 + w / 2, cy + 2), s, font=FB, fill=(30, 28, 26, 255), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def texto(im, xy, s, font, cor, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=font, fill=cor + (255,), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

fundo = Image.fromarray(np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)).convert('RGBA')
T_ENTRA, T_SEGUE, T_SENTA, T_CITA = 2.6, 12.3, 14.6, 16.2

def pos_ela(t):
    if t < T_ENTRA:
        p = estilo.suavizar(t / T_ENTRA); return 430 + (520 - 430) * p, True
    if t < T_SEGUE: return 520, False
    p = estilo.suavizar(cl((t - T_SEGUE) / (T_SENTA - T_SEGUE - 0.4)))
    return 520 + (X_MESA - 520) * p, p < 1

def quadro(t):
    cena = 1 - 0.85 * ap(t, T_CITA, 0.6)
    im = fundo.copy()
    cen = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cen, 'RGBA')
    dc.line([(CENTRO[0] - 430, CHAO), (CENTRO[0] + 430, CHAO)], fill=C + (int(200 * cena),), width=4)
    mesa(dc, cena)
    falando = jan(t, 3.0, 8.0, 0.2)
    boca = 0.5 * falando * (0.5 + 0.5 * math.sin(t * 14))
    olhar = ap(t, 5.6, 0.4) * (1 - ap(t, 7.6, 0.4))   # a colega espia de canto
    colega(dc, X_OUVE, CHAO - 6, cena, -1, t, dict(sorriso=0.3), COR_OUVE, cabelo=False)
    colega(dc, X_FALA, CHAO - 6, cena, 1 if olhar < 0.5 else -1, t, dict(aberta=boca, sorriso=0.15), COR_COLEGA)
    x, andando = pos_ela(t)
    bob = 6 * abs(math.sin(t * 7)) if andando else 0
    sent = ap(t, T_SENTA - 0.4, 0.5)
    lado = 1 if (t < T_SEGUE or sent > 0.5) else -1
    sorri = ap(t, 11.0, 0.6)
    ouvindo = ap(t, 3.4, 0.4) * (1 - sorri)
    ela(dc, x, CHAO - 6 - bob, cena, braco=0.15, lado=lado, sentada=sent, cabeca_baixa=0.15 * ouvindo, t=t,
        emo=dict(sorriso=0.35 + 0.65 * sorri, triste=0.25 * ouvindo))
    vestido(dc, x, CHAO - 6 - bob, cena, sent)
    big = cen.resize((int(W * K), int(H * K)), Image.BICUBIC)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cam.paste(big, (int(W / 2 - CENTRO[0] * K), int(1060 - CENTRO[1] * K)))
    im = Image.alpha_composite(im, cam)
    bx = tela(X_FALA, 0)[0]
    im = balao(im, bx - 40, 700, 'Eu não uso vestido.', jan(t, 3.0, 5.4, 0.2) * cena)
    im = balao(im, bx - 120, 700, 'Sempre acontece alguma coisa...', jan(t, 5.4, 8.0, 0.2) * cena)
    # gancho (visível desde o quadro zero)
    q = 1 - ap(t, 7.8, 0.4)
    im = texto(im, (W / 2, 300), 'Já ouviu um comentário', ebg('Regular', 74), B, q)
    im = texto(im, (W / 2, 390), 'que não era pra você...', ebg('Regular', 74), B, q)
    im = texto(im, (W / 2, 490), 'mas era?', ebg('Italic', 86), G, q * ap(t, 0.8, 0.4))
    f1 = jan(t, 8.2, 12.2)
    im = texto(im, (W / 2, 330), 'É uma isca.', ebg('Medium', 84), B, f1)
    im = texto(im, (W / 2, 440), 'Quem joga quer ver se você morde.', ebg('Italic', 62), G, f1 * ap(t, 8.8))
    f2 = jan(t, 12.4, 16.2)
    im = texto(im, (W / 2, 330), 'Ter razão não obriga', ebg('Regular', 76), B, f2)
    im = texto(im, (W / 2, 425), 'você a provar.', ebg('Italic', 80), G, f2 * ap(t, 13.0))
    f3 = jan(t, 16.6, 20.8)
    im = texto(im, (W / 2, 820), '“Se alguém o censura,', ebg('Italic', 76), B, f3)
    im = texto(im, (W / 2, 915), 'não se defende.”', ebg('Italic', 76), B, f3)
    im = texto(im, (W / 2, 1020), 'Epicteto, Manual, 48 (tradução livre)', ebg('Italic', 36), C, f3 * ap(t, 17.2))
    f4 = ap(t, 21.0)
    im = texto(im, (W / 2, 830), 'Você morde a isca', ebg('Regular', 80), B, f4)
    im = texto(im, (W / 2, 935), 'ou segue?', ebg('Italic', 90), G, f4 * ap(t, 21.5))
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1720), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158, 210), 6)
    return im.convert('RGB')

if capa: quadro(0.0).save(capa)
if len(sys.argv) > 3:   # prévia: salva quadros soltos
    for tt in [float(v) for v in sys.argv[3].split(',')]: quadro(tt).save(saida.with_name(f'isca_{tt:05.1f}.png'))
    sys.exit()
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for k in range(int(T * FPS)):
    t = k / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
print('ok', saida)
