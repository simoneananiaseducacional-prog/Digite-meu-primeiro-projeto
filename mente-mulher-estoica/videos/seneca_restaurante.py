"""Reel "Sêneca vendo o século XXI": restaurante, dois casais no celular.
Duas imagens de IA (Simone gera em outro chat): 1 = Sêneca chocado, 2 = Sêneca com a mão na testa.
As imagens ficam fora do repositório; o caminho vem por argumento.
Base: Sêneca, Cartas a Lucílio, 2.2 ("Nusquam est qui ubique est").
Uso: python3 seneca_restaurante.py img1.png img2.png saida.mp4 [capa.png] [t1,t2,... para prévia]
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 10.0
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.3): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0

img1, img2, saida = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
capa = Path(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] else None
def carregar(p): return Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
A, B = carregar(img1), carregar(img2)
T_TROCA = 5.0
FS = estilo.sem_serifa(46, 800)

def zoom(im, k, foco=(0.3, 0.42)):
    """Zoom lento centrado perto do rosto do Sêneca."""
    w, h = W / k, H / k
    x0 = cl(foco[0] - w / W / 2) * W if False else min(max(foco[0] * W - w / 2, 0), W - w)
    y0 = min(max(foco[1] * H - h / 2, 0), H - h)
    return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BICUBIC)

def caixa(im, linhas, y, a, fonte=None, cor_fundo=(255, 255, 255), cor_txt=(20, 20, 20), sub=None):
    if a < 0.02: return im
    f = fonte or ebg('Medium', 58)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    alt = 74; larg = max(f.getlength(s) for s in linhas) + 80
    h = alt * len(linhas) + 50 + (54 if sub else 0)
    x0 = (W - larg) / 2; dy = 20 * (1 - a)
    d.rounded_rectangle((x0, y + dy, x0 + larg, y + h + dy), radius=26, fill=cor_fundo + (238,))
    for i, s in enumerate(linhas):
        d.text((W / 2, y + 25 + alt * i + alt / 2 + dy), s, font=f, fill=cor_txt + (255,), anchor='mm')
    if sub:
        d.text((W / 2, y + h - 40 + dy), sub, font=ebg('Italic', 36), fill=(110, 100, 90, 255), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def quadro(t):
    k1 = 1.0 + 0.10 * cl(t / T_TROCA)                  # zoom já no quadro zero
    k2 = 1.04 + 0.08 * cl((t - T_TROCA) / (T - T_TROCA))
    fundo = zoom(A, k1)
    mix = ap(t, T_TROCA - 0.15, 0.3)
    if mix > 0: fundo = Image.blend(fundo, zoom(B, k2), mix)
    im = fundo.convert('RGBA')
    # faixa escura no topo para o rótulo fixo
    topo = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(topo)
    for y in range(0, 330):
        dt.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 330))))
    im = Image.alpha_composite(im, topo)
    ImageDraw.Draw(im).text((W / 2, 215), 'Sêneca vendo o século XXI:', font=FS, fill=(255, 255, 255, 255),
                            anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    a1 = 1.0 if t < T_TROCA - 0.3 else cl((T_TROCA - t) / 0.3)
    im = caixa(im, ['Dois casais. Uma mesa.', 'Quatro celulares.', 'Nenhuma conversa.'], 1370, a1)
    a2 = ap(t, T_TROCA + 0.2, 0.4)
    im = caixa(im, ['Conselho do filósofo:'], 1225, a2, fonte=ebg('Italic', 50))
    a3 = ap(t, T_TROCA + 0.9, 0.4)
    im = caixa(im, ['Quem está em todo lugar', 'não está em lugar nenhum.'], 1370, a3,
               sub='Sêneca, Cartas a Lucílio, 2.2')
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1800), '@MENTE_MULHER_ESTOICA',
                          estilo.sem_serifa(26, 500), (255, 255, 255, 200), 6)
    return im.convert('RGB')

if capa: quadro(1.5).save(capa)
if len(sys.argv) > 5:
    for tt in [float(v) for v in sys.argv[5].split(',')]: quadro(tt).save(saida.with_name(f'seneca_{tt:05.1f}.png'))
    sys.exit()
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(k / FPS), np.float32)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
print('ok', saida)
