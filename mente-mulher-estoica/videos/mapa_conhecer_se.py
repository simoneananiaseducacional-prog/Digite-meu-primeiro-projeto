"""Mapa 'Você se conhece... ou só repete quem aprendeu a ser?' refeito (09/12/2026).
A versão anterior teve boas visualizações, mas cortava palavras nas bordas. Aqui todo texto passa por
quebrar_linhas com margem fixa e há checagem de largura (assert).
Fontes: Platão, Apologia, 38a (a vida sem exame); Epicteto, Manual, 51 (até quando adiar o melhor de si). Paráfrases.
Duração final 42 s (o roteiro de 28 s esticado 1,5x para dar tempo de ler). Sem áudio (música escolhida no Instagram). Uso: python3 mapa_conhecer_se.py saida.mp4 [t ...para prévias png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw
W, H, FPS = 1080, 1920, 30
T = 28.0            # tempo do roteiro
LENTO = 1.5         # Simone, 09/12: 28 s ficou rápido demais para ler; o vídeo final tem 42 s
FUNDO, BR, CZ, G = (10, 10, 14), (236, 232, 224), (150, 148, 145), estilo.DOURADO
MARG = 120
def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)

FRASES = [  # (início, fim, texto, cor, tamanho)
    (0.0, 4.2, 'Você se conhece...\nou só repete quem\naprendeu a ser?', BR, 70),
    (4.2, 8.2, 'Sócrates colocou o autoexame no centro da vida filosófica.', BR, 56),
    (8.2, 12.2, 'Conhecer-se não é apenas saber quem você é.', BR, 56),
    (12.2, 16.2, 'É perceber quais escolhas estão construindo o seu caráter.', BR, 56),
    (16.2, 21.4, 'Epicteto levou isso à prática: por quanto tempo você ainda vai adiar quem deseja se tornar?', BR, 54),
    (21.4, 28.0, 'Conhecer-se revela\no caminho.\nO caráter é construído\na cada escolha.', G, 58),
]
def camada_texto(texto, cor, tam):
    f = estilo.playfair(tam)
    linhas = estilo.quebrar_linhas(texto.upper(), f, W - 2 * MARG)
    lh = int(tam * 1.32); lay = Image.new('RGBA', (W, lh * len(linhas) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, l in enumerate(linhas):
        assert f.getlength(l) <= W - 2 * MARG, l          # nada encosta na borda
        d.text((W / 2, 10 + i * lh), l, font=f, fill=cor + (255,), anchor='ma')
    return lay
CAMADAS = [camada_texto(t, c, s) for _, _, t, c, s in FRASES]

# mapa
Y0, FX = 1300, 470                      # chão e bifurcação
EX = [(FX, Y0), (720, 1060)]; RP = [(FX, Y0), (760, 1470)]
OURO = [(FX, Y0), (640, 1270), (740, 1205), (960, 1205)]
def ponto(poli, p):
    seg = [math.dist(a, b) for a, b in zip(poli, poli[1:])]; alvo = sum(seg) * cl(p)
    for (a, b), s in zip(zip(poli, poli[1:]), seg):
        if alvo <= s: k = alvo / s if s else 0; return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        alvo -= s
    return poli[-1]
def parcial(poli, p):
    seg = [math.dist(a, b) for a, b in zip(poli, poli[1:])]; alvo = sum(seg) * cl(p); out = [poli[0]]
    for (a, b), s in zip(zip(poli, poli[1:]), seg):
        if alvo >= s: out.append(b); alvo -= s
        else: k = alvo / s if s else 0; out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); break
    return out
def boneco(d, x, yb, passo, cor=BR):
    s = 1.0; h = 118
    q = (x, yb - 52); o = (x, yb - 92)
    d.ellipse((x - 14, yb - h, x + 14, yb - h + 28), outline=cor, width=4)
    d.line([o, q], fill=cor, width=4)
    a = 22 * math.sin(passo)
    d.line([q, (x - a, yb)], fill=cor, width=4); d.line([q, (x + a, yb)], fill=cor, width=4)
    d.line([(x, yb - 80), (x - 20 - a * 0.4, yb - 52)], fill=cor, width=4)
    d.line([(x, yb - 80), (x + 20 + a * 0.4, yb - 52)], fill=cor, width=4)

f_rot, f_top, f_pe = estilo.playfair(40, True), estilo.sem_serifa(28, 500), estilo.sem_serifa(28, 400)
def quadro(t):
    t = t / LENTO
    im = Image.new('RGBA', (W, H), FUNDO + (255,)); d = ImageDraw.Draw(im)
    estilo.texto_espacado(d, (W / 2, 150), 'MENTE MULHER ESTOICA', f_top, CZ, 4)
    for (a, b, *_), lay in zip(FRASES, CAMADAS):
        al = min(ease((t - a) / 0.45) if a > 0 else 1.0, 1.0 if b >= T else 1 - ease((t - b + 0.35) / 0.35))
        if al > 0:
            l2 = lay.copy(); l2.putalpha(lay.getchannel('A').point(lambda v: int(v * al)))
            im.alpha_composite(l2, (0, 330 + int((1 - al) * 14)))
    d.text((W / 2, 880), '@mente_mulher_estoica', font=f_pe, fill=CZ, anchor='mm')
    # chão
    d.line([(60, Y0), (FX, Y0)], fill=BR, width=3)
    pe = ease((t - 8.4) / 1.2); pr = ease((t - 8.9) / 1.2)
    if pe > 0: d.line(parcial(EX, pe), fill=BR, width=3)
    if pr > 0: d.line(parcial(RP, pr), fill=BR, width=3)
    if pe >= 1: d.text((740, 1045), 'examinar', font=f_rot, fill=G, anchor='lm')
    if pr >= 1: d.text((790, 1485), 'repetir', font=f_rot, fill=CZ, anchor='lm')
    po = ease((t - 16.6) / 4.0)
    if po > 0: d.line(parcial(OURO, po), fill=G, width=6, joint='curve')
    if po >= 1: d.text((960, 1250), 'escolher', font=f_rot, fill=G, anchor='rm')
    # boneco: anda desde o quadro zero até a bifurcação, depois segue o caminho dourado
    if t < 7.8:
        x = 90 + (FX - 30 - 90) * (t / 7.8); boneco(d, x, Y0, t * 7)
    elif t < 16.6:
        boneco(d, FX - 30, Y0, 0)
    else:
        x, y = ponto([(FX - 30, Y0)] + OURO[1:], po)
        boneco(d, x, y, (t * 7) if po < 1 else 0, G if po >= 1 else BR)
    if t > 22.5:
        a = ease((t - 22.5) / 0.6)
        d.text((W / 2, 1690), 'Sócrates: Platão, Apologia, 38a  ·  Epicteto, Manual, 51', font=f_pe, fill=tuple(int(c * a + 10 * (1 - a)) for c in CZ), anchor='mm')
        d.text((W / 2, 1600), 'Salve para lembrar na próxima escolha.', font=estilo.playfair(38, True), fill=tuple(int(c * a + 10 * (1 - a)) for c in BR), anchor='mm')
    return np.asarray(im.convert('RGB'))

if __name__ == '__main__':
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]: Image.fromarray(quadro(float(tt) * LENTO)).save(f'/tmp/claude-0/s/917900966315/scratchpad/mapa_refazer/q_{tt}.png')
        sys.exit()
    g = midia.gravador(sys.argv[1], estatico=False)
    for i in range(int(T * LENTO * FPS)): g.stdin.write(quadro(i / FPS).tobytes())
    g.stdin.close(); g.wait()
