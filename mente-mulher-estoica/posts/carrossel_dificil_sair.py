"""Carrossel 4:5 (9 cards) "Se eu sei que me faz mal, por que é tão difícil sair?". Série Amor & Limites (ep. 4).
Texto aprovado pela Simone após revisão cruzada ChatGPT e Claude (30/11/2026). Sem imagens: só tipografia, lótus e dourado.
Base: Dutton e Painter (1993); Sweet (2019); Stark (2007); Campbell et al. (2003); Epicteto, Manual 1. Referências na legenda.
180 e 190 mantidos só neste carrossel, por decisão da Simone (tema de saída e risco).
Uso: python3 carrossel_dificil_sair.py pasta_saida
"""
import sys, math
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1080, 1350
FUNDO, BR, CL, CZ, G = (11, 11, 11), (242, 238, 230), (205, 199, 190), (140, 134, 126), estilo.DOURADO
FT = Path('/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
X, LARG = 110, W - 220

def petala(d, cx, cy, comp, larg, ang, cor, w):
    pts = []
    for i in range(41):
        t = i / 40; y = -comp * t; x = larg * math.sin(math.pi * t) * (1 - 0.25 * t)
        pts.append((x, y))
    pts += [(-x, y) for x, y in reversed(pts)]
    a = math.radians(ang)
    d.line([(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts], fill=cor, width=w, joint='curve')

def lotus(d, cx, cy, s, cor=G, w=3):
    for ang, k in ((-62, .62), (62, .62), (-30, .85), (30, .85), (0, 1.0)):
        petala(d, cx, cy, 110 * s * k, 30 * s, ang, cor, w)
    d.arc((cx - 80 * s, cy - 14 * s, cx + 80 * s, cy + 22 * s), 10, 170, fill=cor, width=w)

def texto(d, y, s, f, cor, larg=LARG, passo=None, centro=False):
    passo = passo or int(f.size * 1.32)
    for l in estilo.quebrar_linhas(s, f, larg):
        if centro: d.text((W / 2, y), l, font=f, fill=cor, anchor='ms')
        else: d.text((X, y), l, font=f, fill=cor, anchor='ls')
        y += passo
    return y

def moldura(n, ultimo=False):
    im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
    d.text((X, 120), f'{n:02d}/09', font=estilo.sem_serifa(24, 500), fill=CZ, anchor='ls')
    lotus(d, W - X - 22, 122, 0.3, G, 2)
    estilo.texto_espacado(d, (W / 2, H - 80), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 500), CZ, 6)
    if not ultimo:   # convite para deslizar
        ax, ay = W - X, H - 150
        d.text((ax - 60, ay + 9), 'deslize', font=ebg('Italic', 30), fill=G, anchor='rs')
        d.line([(ax - 48, ay), (ax, ay)], fill=G, width=2); d.line([(ax - 14, ay - 10), (ax, ay), (ax - 14, ay + 10)], fill=G, width=2)
    return im, d

def kicker(d, y, s):
    f = estilo.sem_serifa(26, 600); x = X
    for ch in s.upper():
        d.text((x, y), ch, font=f, fill=G, anchor='ls'); x += f.getlength(ch) + 6
    return y + 70

cards = []
# 1. capa
im, d = moldura(1)
lotus(d, W / 2, 470, 1.0, G, 3)
y = texto(d, 640, 'Se eu sei que me faz mal,', ebg('Regular', 78), BR, centro=True)
y = texto(d, y + 6, 'por que é tão difícil sair?', ebg('Italic', 84), G, centro=True)
texto(d, y + 60, 'O que a psicologia e o estoicismo podem nos ajudar a compreender.', ebg('Regular', 38), CL, larg=LARG - 80, centro=True)
cards.append(im)
# 2
im, d = moldura(2)
y = texto(d, 430, 'Saber não basta.', ebg('Medium', 84), BR)
d.line([(X, y - 30), (X + 120, y - 30)], fill=G, width=3)
texto(d, y + 50, 'Reconhecer que uma relação faz mal não elimina automaticamente o apego, o medo, a esperança ou as dificuldades concretas de sair.', ebg('Regular', 48), CL)
cards.append(im)
# 3
im, d = moldura(3)
y = kicker(d, 420, 'Vínculo traumático')
texto(d, y + 20, 'Em relações abusivas, a alternância entre sofrimento e alívio, somada ao desequilíbrio de poder, pode fortalecer o vínculo emocional.', ebg('Regular', 52), BR)
cards.append(im)
# 4
im, d = moldura(4)
y = kicker(d, 420, 'Reforço intermitente')
texto(d, y + 20, 'Quando o carinho aparece de forma imprevisível, a expectativa de que os bons momentos voltem pode dificultar o afastamento.', ebg('Regular', 52), BR)
cards.append(im)
# 5
im, d = moldura(5)
y = texto(d, 360, 'Quando você começa\na duvidar de si.', ebg('Medium', 66), BR)
y += 50
d.text((X, y), 'Gaslighting', font=ebg('Italic', 54), fill=G, anchor='ls'); y = texto(d, y + 62, 'Desestabilização da confiança na própria percepção.', ebg('Regular', 44), CL)
y += 46
d.text((X, y), 'Controle coercitivo', font=ebg('Italic', 54), fill=G, anchor='ls'); texto(d, y + 62, 'Comportamentos repetidos que restringem a sua autonomia.', ebg('Regular', 44), CL)
cards.append(im)
# 6
im, d = moldura(6)
y = texto(d, 430, 'Sentir falta não prova que era amor saudável.', ebg('Medium', 70), BR)
d.line([(X, y - 20), (X + 120, y - 20)], fill=G, width=3)
texto(d, y + 50, 'A saudade pode coexistir com a consciência de que aquela relação fazia mal.', ebg('Regular', 48), CL)
cards.append(im)
# 7
im, d = moldura(7)
y = texto(d, 330, 'Recupere sua autonomia com segurança.', ebg('Medium', 66), BR)
y = texto(d, y + 30, 'Busque apoio, orientação profissional e preserve registros somente se for seguro.', ebg('Regular', 44), CL)
y = texto(d, y + 30, 'Em caso de ameaça, procure ajuda especializada para planejar sua segurança.', ebg('Regular', 44), CL)
by = y + 40
d.rounded_rectangle((X, by, W - X, by + 120), radius=18, outline=G, width=2)
d.text((W / 2, by + 76), 'Orientação: 180   ·   Emergência: 190', font=ebg('Medium', 46), fill=G, anchor='ms')
cards.append(im)
# 8
im, d = moldura(8)
y = texto(d, 340, 'Estoicismo não é suportar tudo.', ebg('Medium', 68), BR)
y = texto(d, y + 40, '“Algumas coisas dependem\nde nós; outras não.”', ebg('Italic', 54), G)
d.text((X, y), 'Epicteto, Manual, 1', font=ebg('Regular', 32), fill=CZ, anchor='ls')
texto(d, y + 90, 'Você não controla a mudança do outro. Pode buscar apoio e proteção dentro das suas possibilidades.', ebg('Regular', 46), CL)
cards.append(im)
# 9
im, d = moldura(9, ultimo=True)
y = texto(d, 380, 'Não transforme sua dificuldade em culpa.', ebg('Medium', 70), BR)
y = texto(d, y + 40, 'Compreender o que acontece é parte do caminho para recuperar a sua autonomia.', ebg('Regular', 48), CL)
y = texto(d, y + 50, 'Salve este conteúdo, se for seguro.', ebg('Italic', 54), G)
d.text((X, y + 30), 'Material educativo, não diagnóstico.', font=ebg('Regular', 32), fill=CZ, anchor='ls')
cards.append(im)

def centralizar(im, topo=190, base=H - 190):
    # o conteúdo fica entre a numeração e o 'deslize'; move o bloco para o centro dessa faixa
    import numpy as np
    a = np.asarray(im).astype(int); faixa = a[topo:base]
    linhas = np.where((np.abs(faixa - np.array(FUNDO)).sum(axis=2) > 30).any(axis=1))[0]
    if not len(linhas): return im
    y0, y1 = topo + linhas[0], topo + linhas[-1]
    alvo = (topo + base) // 2 - (y1 - y0) // 2
    bloco = im.crop((0, y0, W, y1 + 1)); novo = im.copy()
    ImageDraw.Draw(novo).rectangle((0, topo, W, base), fill=FUNDO); novo.paste(bloco, (0, alvo)); return novo
cards = [centralizar(c) for c in cards]
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for i, c in enumerate(cards, 1): c.save(out / f'dificil_sair_{i:02d}.jpg', quality=95)
folha = Image.new('RGB', (360 * 5, 450 * 2), (40, 40, 40))
for i, c in enumerate(cards): folha.paste(c.resize((360, 450)), (360 * (i % 5), 450 * (i // 5)))
folha.save(out / 'folha.jpg'); print('ok', out)
