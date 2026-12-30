"""Reel "Ela só pintou o cabelo" (série "Viver a própria vida", abertura). Cena desenhada em código, sem IA.
Mãe madura (cabelo loiro na altura do ombro, óculos) se olha no espelho; o filho elogia; ela pensa na avó;
o filho pergunta "e você, gostou?". Reflexão: Davidai & Gilovich, 2018. Roteiro: roteiros/2026-12-13-reel-ela-so-pintou-o-cabelo.md
Uso: python3 reel_so_pintou_o_cabelo.py saida.mp4 [capa.png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia, personagens as P
from personagens import ele, expressao, _corpo, _rosto, _rgba
from PIL import Image, ImageDraw
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 30.5
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
LOIRO = (222, 196, 132)
K = 1.6                      # escala da cena (bonecos maiores)
SW, SH = int(W / K), int(H / K)
CHAO = 900                   # chão nas coordenadas da cena
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.6): return estilo.suavizar(cl((t - t0) / d))
def mix(a, b, p): return a + (b - a) * p

saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None
FUNDO = Image.fromarray(np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)).convert('RGBA')

def mae(d, x, y, a=1.0, braco=0.0, lado=1, emo=None, cb=0.0, t=0.0):
    if a <= 0.01: return
    hy0 = y - 240 + 16 * cb; hx0 = x + lado * 8 * cb
    P.CABELO = LOIRO
    P._cabelo_liso(d, hx0, hy0, a, 62, t)
    hx, hy = _corpo(d, x, y, G, a, 0, braco, cb, lado)
    _rosto(d, hx, hy, G, a, cb)
    d.chord((hx - 36, hy - 36, hx + 36, hy + 36), 200, 340, fill=LOIRO + (int(255 * a),), outline=_rgba(G, a), width=3)
    oy = hy - 2 + 12 * cb                                    # óculos
    for s in (-1, 1):
        d.ellipse((hx + s * 13 - 11, oy - 10, hx + s * 13 + 11, oy + 10), outline=_rgba(G, a), width=3)
    d.line([(hx - 2, oy), (hx + 2, oy)], fill=_rgba(G, a), width=3)
    if emo: expressao(d, hx, hy + 12 * cb, G, a, **emo)

def espelho(d, a, x=140):
    d.rounded_rectangle((x - 80, 480, x + 80, 860), radius=76, outline=_rgba(G, a), width=5)
    d.line([(x - 40, 540), (x - 10, 520)], fill=_rgba(G, a * 0.5), width=3)

def cena_para_tela(cena, zoom=1.0, foco=(SW / 2, SH / 2)):
    """Amplia a cena K*zoom vezes, mantendo o ponto `foco` no centro do quadro (com zoom)."""
    k = K * zoom
    big = cena.resize((int(SW * k), int(SH * k)), Image.LANCZOS)
    cx = mix(SW / 2, foco[0], cl(zoom - 1)) * k; cy = mix(SH / 2, foco[1], cl(zoom - 1)) * k
    ox, oy = int(W / 2 - cx), int(H / 2 - cy)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.paste(big, (ox, oy), big)
    return out

def texto(d, linhas, y, tam, cor, a, italico=False):
    if a <= 0.01: return
    f = estilo.serifa_italica(tam, 500) if italico else estilo.serifa(tam, 500)
    for l in linhas:
        w = d.textlength(l, font=f); d.text(((W - w) / 2, y), l, font=f, fill=cor + (int(255 * a),)); y += tam * 1.28

def fala(d, quem, linhas, a, y=1560):
    if a <= 0.01: return
    f2 = estilo.sem_serifa(34, 600); w = d.textlength(quem, font=f2)
    d.text(((W - w) / 2, y - 62), quem, font=f2, fill=G + (int(255 * a),))
    texto(d, linhas, y, 66, B, a, italico=True)

# tempos das cenas
S = [0, 3.5, 7.0, 11.0, 15.0, 19.5, 24.5, 28.0, T]
def janela(t, i, fade=0.4):
    return ap(t, S[i], fade) * (1 - ap(t, S[i + 1] - fade, fade)) if i < 7 else ap(t, S[i], fade)

def quadro(t):
    img = FUNDO.copy()
    cena = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(cena)
    top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(top)
    zoom, foco = 1.0, (SW / 2, SH / 2)
    xm, xf = 300, 470
    # 1: espelho, ela mexe no cabelo e se vira
    a = janela(t, 0, 0.3) if t > 0.3 else 1.0
    if a > 0.01:
        espelho(d, a)
        mae(d, xm, CHAO, a, braco=0.55 + 0.35 * math.sin(t * 3.2), lado=-1 if t < 2.2 else 1, emo={'sorriso': 1}, t=t)
        texto(dt, ['Ela só pintou o cabelo.'], 300, 78, B, a * ap(t, 0.0, 0.3))
    # 2 a 4: diálogo com o filho
    for i in (1, 2, 3):
        a = janela(t, i)
        if a <= 0.01: continue
        entra = ap(t, S[1], 1.2) if i == 1 else 1.0
        if i == 1: emo, cb, bf = {'sorriso': 1}, 0.0, 0.6
        elif i == 2:
            p = ap(t, S[2] + 0.4, 1.4); emo, cb, bf = {'sorriso': 1 - p, 'triste': 0.7 * p}, 0.45 * p, 0.0
        else: emo, cb, bf = {'triste': 0.5}, 0.3 + 0.1 * math.sin(t), 0.25
        mae(d, xm - 40, CHAO, a, lado=1, emo=emo, cb=cb, t=t)
        ele(d, mix(SW + 60, xf, entra), CHAO, a, braco=bf, emo={'sorriso': 1} if i == 1 else {'sorriso': 0.1, 'triste': 0.3 if i == 3 else 0}, t=t)
        if i == 1: fala(dt, 'FILHO', ['Ficou lindo, mãe!'], a * ap(t, S[1] + 0.8))
        if i == 2: fala(dt, 'MÃE', ['Ai, tomara…', 'sua avó vai falar, viu.'], a * ap(t, S[2] + 0.3))
        if i == 3: fala(dt, 'FILHO', ['Mãe…', 'e você, gostou?'], a * ap(t, S[3] + 0.3))
    # 5: close no rosto
    a = janela(t, 4)
    if a > 0.01:
        mae(d, xm - 40, CHAO, a, lado=1, emo={'triste': 0.6}, cb=0.2, t=t)
        zoom = 1 + 0.75 * ap(t, S[4], 1.5); foco = (xm - 40, CHAO - 150)
        texto(dt, ['Ela já é adulta.', 'Mas ainda não se sente', 'livre para escolher.'], 260, 70, B, a * ap(t, S[4] + 0.8))
    # 6: lembranças
    a = janela(t, 5)
    if a > 0.01:
        for j, (esc, x, rot) in enumerate([(0.5, 150, 'infância'), (0.75, 330, 'adolescência'), (1.0, 520, 'hoje')]):
            aj = a * ap(t, S[5] + 0.3 + 0.9 * j)
            if aj <= 0.01: continue
            sub = Image.new('RGBA', (400, 620), (0, 0, 0, 0)); ds = ImageDraw.Draw(sub)
            mae(ds, 200, 560, aj, braco=0.7, emo={'sorriso': 1 - 0.6 * j / 2}, t=t)
            sub = sub.resize((int(400 * esc), int(620 * esc)), Image.LANCZOS)
            cena.alpha_composite(sub, (int(x - 200 * esc), int(CHAO - 560 * esc)))
            f = estilo.sem_serifa(30, 500); X = W / 2 + (x - SW / 2) * K; w = dt.textlength(rot, font=f)
            dt.text((X - w / 2, H / 2 + (CHAO - SH / 2) * K + 40), rot, font=f, fill=C + (int(255 * aj),))
        texto(dt, ['Os arrependimentos', 'que mais duram são sobre', 'quem a gente queria ser.'], 260, 68, B, a * ap(t, S[5] + 0.2))
    # 7: de volta ao espelho, ela sorri
    a = janela(t, 6)
    if a > 0.01:
        espelho(d, a)
        p = ap(t, S[6] + 0.8, 1.0)
        mae(d, xm, CHAO, a, braco=0.9 * p, lado=-1, emo={'sorriso': p, 'triste': 0.4 * (1 - p)}, t=t)
        fala(dt, 'MÃE', ['Gostei.'], a * ap(t, S[6] + 1.4))
        texto(dt, ['Nem sempre é', 'sobre o cabelo.'], 300, 78, B, a * ap(t, S[6] + 2.0))
    # 8: pedido
    a = janela(t, 7)
    texto(dt, ['Manda para quem', 'ainda pede permissão', 'para viver.'], 790, 84, G, a)
    img.alpha_composite(cena_para_tela(cena, zoom, foco))
    img.alpha_composite(top)
    dd = ImageDraw.Draw(img, 'RGBA')
    estilo.texto_espacado(dd, (W / 2, 1760), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (170, 165, 158, 210), 6)
    return img.convert('RGB')

if __name__ == '__main__':
    if capa: quadro(9.5).save(capa)
    if len(sys.argv) > 3:   # modo prévia: salva quadros soltos
        for tt in sys.argv[3].split(','): quadro(float(tt)).save(saida.with_name(f'q_{tt}.png'))
        sys.exit()
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for k in range(int(T * FPS)):
        t = k / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.5)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
