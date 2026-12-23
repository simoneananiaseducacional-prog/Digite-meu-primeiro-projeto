"""Reel com bonecos: "Se você me acha grossa, agradeça ao meu estoicismo.
A primeira reação eu já venci em silêncio."
Inspiração de formato: post "Ela disse" (TikTok) sobre a narradora da cabeça; texto próprio da página.
Quadro zero com ação: a outra pessoa já entra andando, com o gancho visível.
Alguém provoca; acima da cabeça dela explode a "narradora" (o primeiro movimento);
ela respira, o balão murcha e ela responde com calma.
Base: Sêneca, Sobre a ira, II, 3-4 (primeiro movimento involuntário x escolha).
Uso: python3 narradora.py saida.mp4 [capa.png] [t1,t2,... para prévia]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from personagens import ela, _corpo, _rosto, expressao
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 15.0
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
VERMELHO = (205, 70, 60)
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.3): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.25): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
def lerp(a, b, p): return a + (b - a) * p
saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None

CHAO, K, CENTRO = 1250, 1.25, (540, 1080)
def tela(x, y): return (W / 2 + (x - CENTRO[0]) * K, 1060 + (y - CENTRO[1]) * K)
X_ELA, X_OUTRA = 330, 720
COR_OUTRA = (175, 175, 175)
FB = estilo.sem_serifa(40, 600)
FN = estilo.sem_serifa(46, 800)

def outra(d, x, y, a, lado, emo):
    """Boneco cinza neutro, cabelo na altura do queixo."""
    if a <= 0.01: return
    hx, hy = _corpo(d, x, y, COR_OUTRA, a, 0.0, 0.0, 0, lado)
    d.chord((hx - 42, hy - 44, hx + 42, hy + 40), 180, 360, fill=(70, 68, 66, int(255 * a)))
    for s in (-1, 1):
        d.polygon([(hx + s * 42, hy - 6), (hx + s * 44, hy + 34), (hx + s * 26, hy + 36), (hx + s * 30, hy)], fill=(70, 68, 66, int(255 * a)))
    _rosto(d, hx, hy, COR_OUTRA, a, 0)
    expressao(d, hx, hy, COR_OUTRA, a, **emo)

def balao(im, cx, cy, s, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w = FB.getlength(s) + 70; h = 92; x0 = min(max(cx - w / 2, 40), W - 40 - w)
    d.rounded_rectangle((x0, cy - h / 2, x0 + w, cy + h / 2), radius=40, fill=(225, 222, 215, 245))
    d.polygon([(cx - 18, cy + h / 2 - 2), (cx + 18, cy + h / 2 - 2), (cx + 6, cy + h / 2 + 34)], fill=(225, 222, 215, 245))
    d.text((x0 + w / 2, cy + 2), s, font=FB, fill=(30, 28, 26, 255), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def narradora(im, t, a, esc):
    """Balão de pensamento caótico acima da cabeça dela (a narradora desequilibrada)."""
    if a < 0.02 or esc < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    hx, hy = tela(X_ELA, CHAO - 246)
    cx, cy = W / 2 - 40, 650
    tremor = 7 * math.sin(t * 31) * a
    cx += tremor
    rw, rh = 400 * esc, 190 * esc
    nuvem = (232, 228, 220, 250)
    for ang in range(0, 360, 30):   # borda em bolhas
        r = math.radians(ang); bx = cx + rw * 0.86 * math.cos(r); by = cy + rh * 0.8 * math.sin(r)
        d.ellipse((bx - 82 * esc, by - 70 * esc, bx + 82 * esc, by + 70 * esc), fill=nuvem)
    d.ellipse((cx - rw, cy - rh, cx + rw, cy + rh), fill=nuvem)
    for i, (f, rr) in enumerate([(0.72, 24), (0.86, 15)]):   # bolinhas até a cabeça
        bx = lerp(cx - 60, hx, f); by = lerp(cy + rh, hy - 60, f)
        d.ellipse((bx - rr * esc, by - rr * esc, bx + rr * esc, by + rr * esc), fill=nuvem)
    if esc > 0.5:
        k = cl((esc - 0.5) / 0.5)
        rng = np.random.default_rng(int(t * 12))   # rabiscos que mudam ~12 vezes por segundo
        for _ in range(3):
            pts = [(cx + rng.uniform(-300, 300), cy + rng.uniform(-120, 120)) for _ in range(6)]
            d.line(pts, fill=VERMELHO + (int(70 * k),), width=3, joint='curve')
        for sx in (-1, 1):   # raios dourados
            x0 = cx + sx * 300; y0 = cy - 120
            d.line([(x0, y0), (x0 + sx * 24, y0 + 40), (x0 - sx * 6, y0 + 44), (x0 + sx * 22, y0 + 96)], fill=G + (int(255 * k),), width=7)
        for j, (s, dy) in enumerate([('CARA FECHADA?!', -52), ('AGORA EU RESPONDO!', 48)]):
            jx = 6 * math.sin(t * 27 + j * 2); jy = 5 * math.cos(t * 23 + j)
            d.text((cx + jx, cy + dy + jy), s, font=FN, fill=VERMELHO + (int(255 * k),), anchor='mm',
                   stroke_width=5, stroke_fill=(232, 228, 220, int(255 * k)))
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def texto(im, xy, s, font, cor, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=font, fill=cor + (255,), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

fundo = Image.fromarray(np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)).convert('RGBA')
T_PROVOCA, T_NARRA, T_MURCHA, T_RESPONDE, T_FIM = 1.6, 3.4, 6.6, 7.4, 9.4

def quadro(t):
    cena = 1 - 0.95 * ap(t, T_FIM, 0.6)
    im = fundo.copy()
    cen = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cen, 'RGBA')
    dc.line([(CENTRO[0] - 430, CHAO), (CENTRO[0] + 430, CHAO)], fill=C + (int(200 * cena),), width=4)
    # a outra pessoa já entra andando no quadro zero
    p = estilo.suavizar(cl((t + 0.5) / 2.0))
    xo = lerp(X_OUTRA + 260, X_OUTRA, p); bob = 6 * abs(math.sin(t * 7)) if p < 1 else 0
    falando = jan(t, T_PROVOCA, T_NARRA, 0.15)
    outra(dc, xo, CHAO - 6 - bob, cena, -1, dict(sorriso=0.25, aberta=0.4 * falando * (0.5 + 0.5 * math.sin(t * 14))))
    raiva = jan(t, T_NARRA, T_MURCHA + 0.3, 0.4)
    respira = jan(t, T_MURCHA - 0.2, T_RESPONDE + 0.2, 0.3)   # peito sobe levemente
    calma = ap(t, T_MURCHA + 0.2, 0.5)
    fala = jan(t, T_RESPONDE, T_FIM, 0.15)
    ela(dc, X_ELA, CHAO - 6 - 8 * respira, cena, braco=0.1, lado=1, t=t,
        emo=dict(raiva=0.8 * raiva * (1 - calma), sorriso=0.6 * calma + 0.2 * (1 - raiva),
                 aberta=0.3 * fala * (0.5 + 0.5 * math.sin(t * 13))))
    big = cen.resize((int(W * K), int(H * K)), Image.BICUBIC)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cam.paste(big, (int(W / 2 - CENTRO[0] * K), int(1060 - CENTRO[1] * K)))
    im = Image.alpha_composite(im, cam)
    im = balao(im, tela(X_OUTRA, 0)[0], 790, 'Nossa, que cara fechada, hein?', jan(t, T_PROVOCA, T_NARRA + 0.2, 0.2) * cena)
    # a narradora cresce, treme e murcha quando ela respira
    esc = estilo.suavizar(cl((t - T_NARRA) / 0.5)) * (1 - estilo.suavizar(cl((t - T_MURCHA) / 0.7)))
    im = narradora(im, t, cena, esc)
    im = texto(im, (W / 2, 1450), 'respira...', ebg('Italic', 54), C, jan(t, T_MURCHA - 0.1, T_RESPONDE + 0.3, 0.25) * cena)
    im = balao(im, tela(X_ELA, 0)[0] + 60, 790, 'Dia longo. E você, tudo bem?', jan(t, T_RESPONDE, T_FIM, 0.2) * cena)
    # gancho fixo desde o quadro zero
    im = texto(im, (W / 2, 300), 'Se você me acha grossa...', ebg('Regular', 78), B, 1.0)
    f1 = ap(t, T_FIM + 0.2, 0.4)
    im = texto(im, (W / 2, 760), '...agradeça ao', ebg('Regular', 78), B, f1)
    im = texto(im, (W / 2, 855), 'meu estoicismo.', ebg('Italic', 88), G, f1 * ap(t, T_FIM + 0.6, 0.4))
    f2 = ap(t, T_FIM + 1.6, 0.5)
    im = texto(im, (W / 2, 1010), 'A primeira reação', ebg('Regular', 70), B, f2)
    im = texto(im, (W / 2, 1095), 'eu já venci em silêncio.', ebg('Italic', 76), G, f2 * ap(t, T_FIM + 2.1, 0.4))
    im = texto(im, (W / 2, 1210), 'Sêneca, Sobre a ira, II, 3–4', ebg('Italic', 36), C, ap(t, T_FIM + 2.8, 0.4))
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1720), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158, 210), 6)
    return im.convert('RGB')

if capa: quadro(4.6).save(capa)   # capa: a narradora no auge, com o gancho
if len(sys.argv) > 3:
    for tt in [float(v) for v in sys.argv[3].split(',')]: quadro(tt).save(saida.with_name(f'narradora_{tt:05.1f}.png'))
    sys.exit()
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for k in range(int(T * FPS)):
    t = k / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
print('ok', saida)
