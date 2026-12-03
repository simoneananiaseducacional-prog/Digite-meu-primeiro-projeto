"""Reel com bonecos: "Tem gente que quer entrar na sua vida... mas não quer cuidar do espaço que ocupa."
Quadro zero com ação: a visita já está entrando pela porta.
Cartões (seu tempo, sua energia, seus segredos) passam para a visita; ela pede ajuda e ouve "Agora não dá";
ela abre a porta com calma e a visita sai.
Base: Sêneca, Cartas a Lucílio, 3.2 ("post amicitiam credendum est, ante amicitiam iudicandum").
Uso: python3 acesso.py saida.mp4 [pasta/capa.png -> gera capa_evoluir.png e capa_selecione.png] [t1,t2,... para prévia]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia, personagens
from personagens import ela, _corpo, _rosto, _rgba, expressao
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 25.0
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.3): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.25): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
def lerp(a, b, p): return a + (b - a) * p
saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None

CHAO, K, CENTRO = 1250, 1.25, (540, 1080)
def tela(x, y): return (W / 2 + (x - CENTRO[0]) * K, 1060 + (y - CENTRO[1]) * K)
X_ELA, X_SOFA, X_PORTA = 215, 500, 860
COR_VISITA = (175, 175, 175)
FB = estilo.sem_serifa(40, 600)
FC = estilo.sem_serifa(28, 600)
CARTOES = [(4.0, 'Seu tempo'), (5.2, 'Sua energia'), (6.4, 'Seus segredos')]

def visita(d, x, y, a, lado, t, emo, sentada=0.0, andando=False):
    """Boneco cinza neutro, cabelo na altura do queixo."""
    if a <= 0.01: return
    hx, hy = _corpo(d, x, y, COR_VISITA, a, sentada, 0.0, 0, lado)
    d.chord((hx - 42, hy - 44, hx + 42, hy + 40), 180, 360, fill=(70, 68, 66, int(255 * a)))
    for s in (-1, 1):
        d.polygon([(hx + s * 42, hy - 6), (hx + s * 44, hy + 34), (hx + s * 26, hy + 36), (hx + s * 30, hy)], fill=(70, 68, 66, int(255 * a)))
    _rosto(d, hx, hy, COR_VISITA, a, 0)
    expressao(d, hx, hy, COR_VISITA, a, **emo)

def cenario(d, a, abre):
    if a <= 0.01: return
    c = C + (int(220 * a),)
    # sofá
    d.rounded_rectangle((X_SOFA - 110, CHAO - 150, X_SOFA + 110, CHAO - 82), radius=18, outline=c, width=5)
    d.rounded_rectangle((X_SOFA - 130, CHAO - 82, X_SOFA + 130, CHAO - 40), radius=14, outline=c, width=5)
    d.line([(X_SOFA - 115, CHAO - 40), (X_SOFA - 115, CHAO)], fill=c, width=5)
    d.line([(X_SOFA + 115, CHAO - 40), (X_SOFA + 115, CHAO)], fill=c, width=5)
    # porta: batente fixo e folha que gira (fica mais estreita quando aberta)
    d.rectangle((X_PORTA - 60, CHAO - 340, X_PORTA + 60, CHAO), outline=c, width=5)
    lw = 120 * (1 - 0.8 * abre)
    d.rectangle((X_PORTA - 60, CHAO - 340, X_PORTA - 60 + lw, CHAO), fill=(30, 28, 26, int(235 * a)), outline=G + (int(200 * a),), width=4)
    d.ellipse((X_PORTA - 60 + lw - 22, CHAO - 175, X_PORTA - 60 + lw - 10, CHAO - 163), fill=G + (int(220 * a),))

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
T_CITA = 16.4

def pos_visita(t):
    """Entra pela porta, vai ao sofá, senta; depois levanta e sai."""
    if t < 3.2:
        p = estilo.suavizar(cl((t + 0.6) / 3.8)); return lerp(X_PORTA, X_SOFA, p), 0.0, -1, True
    if t < 12.8:
        return X_SOFA, ap(t, 3.2, 0.5), -1, False
    p = estilo.suavizar(cl((t - 13.4) / 2.4))
    return lerp(X_SOFA, X_PORTA + 160, p), 1 - ap(t, 12.8, 0.5), 1, 0 < p < 1

def quadro(t, textos=True):
    cena = 1 - 0.85 * ap(t, T_CITA, 0.6)
    im = fundo.copy()
    cen = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(cen, 'RGBA')
    dc.line([(CENTRO[0] - 430, CHAO), (CENTRO[0] + 430, CHAO)], fill=C + (int(200 * cena),), width=4)
    abre = ap(t, -1, 0.1) * (1 - ap(t, 2.6, 0.5)) + ap(t, 12.6, 0.6) * (1 - ap(t, 16.2, 0.5))
    cenario(dc, cena, abre)
    # ela vai até a porta para abrir (12 a 13,5 s) e volta a ficar de frente
    xe = X_ELA; bob_e = 0
    pedido = jan(t, 8.0, 12.0, 0.2)
    perda = sum(ap(t, t0 + 0.9, 0.9) for t0, _ in CARTOES) / len(CARTOES) * (1 - ap(t, 13.4, 1.0))
    calma = ap(t, 12.0, 0.6)
    ela(dc, xe, CHAO - 6 - bob_e, cena, braco=0.45 * pedido + 0.6 * calma * (1 - ap(t, 15.5, 0.6)), lado=1, t=t,
        emo=dict(sorriso=0.4 * (1 - perda) + 0.5 * calma, triste=0.6 * perda * (1 - calma)))
    xv, sent, lv, andando = pos_visita(t)
    bob_v = 6 * abs(math.sin(t * 7)) if andando else 0
    visita(dc, xv, CHAO - 6 - bob_v, cena * (1 - ap(t, 15.6, 0.4)), lv, t,
           dict(sorriso=0.45, aberta=0.4 * jan(t, 10.0, 11.8, 0.1) * (0.5 + 0.5 * math.sin(t * 14))), sentada=sent)
    big = cen.resize((int(W * K), int(H * K)), Image.BICUBIC)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cam.paste(big, (int(W / 2 - CENTRO[0] * K), int(1060 - CENTRO[1] * K)))
    im = Image.alpha_composite(im, cam)
    # cartões saem da mão dela e se empilham ao lado da visita
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ex, ey = tela(X_ELA + 90, CHAO - 250)
    for i, (t0, rot) in enumerate(CARTOES):
        a = ap(t, t0 - 0.2, 0.3) * cena * (1 - ap(t, 14.4, 0.4))
        if a <= 0.01: continue
        p = estilo.suavizar(cl((t - t0 - 0.6) / 0.9)) * (1 - ap(t, 13.4 + 0.15 * i, 0.9))   # voltam para ela
        sx, sy = tela(X_SOFA + 165, CHAO - 120 - i * 50)
        x = lerp(ex, sx, p); y = lerp(ey, sy, p) - 110 * p * (1 - p)
        d.rounded_rectangle((x - 122, y - 26, x + 122, y + 26), radius=12, fill=(24, 22, 20, int(240 * a)), outline=G + (int(255 * a),), width=3)
        d.text((x, y), rot, font=FC, fill=B + (int(255 * a),), anchor='mm')
    im = Image.alpha_composite(im, lay)
    im = balao(im, tela(X_ELA, 0)[0], 760, 'Me ajuda com uma coisa?', jan(t, 8.2, 10.2, 0.2) * cena)
    im = balao(im, tela(X_SOFA, 0)[0], 860, 'Agora não dá.', jan(t, 10.0, 12.2, 0.2) * cena)
    if not textos: return im.convert('RGB')
    q = 1 - ap(t, 7.8, 0.4)
    im = texto(im, (W / 2, 310), 'Tem gente que quer', ebg('Regular', 76), B, q)
    im = texto(im, (W / 2, 405), 'entrar na sua vida...', ebg('Italic', 84), G, q)
    f1 = jan(t, 8.0, 12.4)
    im = texto(im, (W / 2, 310), '...mas não quer cuidar', ebg('Regular', 74), B, f1)
    im = texto(im, (W / 2, 400), 'do espaço que ocupa.', ebg('Italic', 80), G, f1 * ap(t, 8.5))
    f2 = jan(t, 12.6, 16.4)
    im = texto(im, (W / 2, 310), 'Acesso não é direito.', ebg('Regular', 76), B, f2)
    im = texto(im, (W / 2, 405), 'É confiança.', ebg('Italic', 84), G, f2 * ap(t, 13.2))
    f3 = jan(t, 16.8, 21.2)
    im = texto(im, (W / 2, 800), '“Depois da amizade, confia-se;', ebg('Italic', 66), B, f3)
    im = texto(im, (W / 2, 885), 'antes dela, julga-se.”', ebg('Italic', 66), B, f3)
    im = texto(im, (W / 2, 985), 'Sêneca, Cartas a Lucílio, 3.2', ebg('Italic', 36), C, f3 * ap(t, 17.4))
    f4 = ap(t, 21.4)
    im = texto(im, (W / 2, 830), 'Quem tem acesso', ebg('Regular', 80), B, f4)
    im = texto(im, (W / 2, 935), 'à sua vida hoje?', ebg('Italic', 88), G, f4 * ap(t, 21.9))
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1720), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158, 210), 6)
    return im.convert('RGB')

CAPAS = {   # capa para "Editar capa": cena com os cartões já com a visita + título grande
    'evoluir': [('Você sabe se', 'Regular', 92, B), ('essa amizade', 'Regular', 92, B), ('te faz evoluir?', 'Italic', 104, G)],
    'selecione': [('Selecione', 'Regular', 104, B), ('suas amizades.', 'Italic', 110, G)],
}
def fazer_capa(linhas, caminho):
    im = quadro(7.6, textos=False).convert('RGBA')
    y0 = 470 - (len(linhas) - 1) * 55   # dentro do recorte 3:4 da grade
    for i, (s_, peso, tam, cor) in enumerate(linhas):
        im = texto(im, (W / 2, y0 + i * 112), s_, ebg(peso, tam), cor, 1.0)
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1600), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158, 210), 6)
    im.convert('RGB').save(caminho)

if capa:
    for nome, linhas in CAPAS.items(): fazer_capa(linhas, capa.with_name(f'capa_{nome}.png'))
if len(sys.argv) > 3:
    for tt in [float(v) for v in sys.argv[3].split(',')]: quadro(tt).save(saida.with_name(f'acesso_{tt:05.1f}.png'))
    sys.exit()
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for k in range(int(T * FPS)):
    t = k / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
print('ok', saida)
