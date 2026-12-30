"""Reel 9:16 do manifesto com a foto real da Simone de fundo (ideia dela): nos 2 primeiros segundos a foto aparece nítida,
em preto e branco, com a abertura em cima (gancho); depois escurece e os itens entram um por um por cima, até o fecho
com Sêneca (Cartas a Lucílio, 113). 23 s. Texto e desenho vêm de posts/manifesto.py.
Uso: python3 manifesto_foto_reel.py foto.jpg saida.mp4 [capa.png]   # a foto nunca vai para o repositório
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/posts')
import estilo, midia
from manifesto import desenhar_texto, ITENS, FUNDO
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 23.0
T_ESCURECE, D_ESCURECE = 2.0, 1.5
ENTRADAS = [3.4 + 1.6 * k for k in range(len(ITENS))] + [16.4]
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)

foto = Image.open(sys.argv[1]).convert('RGB')
cw = int((1230 - 80) * W / H); x0 = max(0, min(foto.width - cw, 60))
f = foto.crop((x0, 80, x0 + cw, 1230)).filter(ImageFilter.MedianFilter(3))   # sem o coração e os pontinhos do story
f = ImageEnhance.Contrast(ImageOps.grayscale(f)).enhance(1.12).resize((W, H), Image.LANCZOS).convert('RGB')
DESCE = 380                                                                     # a foto desce: a abertura fica no preto, acima da cabeça
fa = np.empty((H, W, 3), np.float32); fa[:] = FUNDO; fa[DESCE:] = np.asarray(f, np.float32)[:H - DESCE]
topo = np.clip(1 - (np.arange(H) - DESCE) / 260, 0, 1)[:, None, None] ** 1.2     # a borda de cima da foto some no preto
claro = fa * (1 - topo) + np.array(FUNDO, np.float32) * topo
escuro = claro * 0.2 + np.array(FUNDO, np.float32) * 0.8
kw = dict(h=H, topo=330, fim=H - 300)
claro_img = Image.fromarray(claro.astype(np.uint8)); escuro_img = Image.fromarray(escuro.astype(np.uint8))
inicio = np.asarray(desenhar_texto(0, False, fundo=claro_img, **kw), np.float32)
etapas = [np.asarray(desenhar_texto(n, False, fundo=escuro_img, **kw), np.float32) for n in range(len(ITENS) + 1)] + \
         [np.asarray(desenhar_texto(len(ITENS), True, fundo=escuro_img, **kw), np.float32)]

def quadro(t):
    if t < ENTRADAS[0]:
        p = sv((t - T_ESCURECE) / D_ESCURECE); img = inicio * (1 - p) + etapas[0] * p
    else:
        k = sum(1 for e in ENTRADAS if t >= e)
        p = sv((t - ENTRADAS[k - 1]) / 0.6); img = etapas[k - 1] * (1 - p) + etapas[k] * p
    z = 1 + 0.04 * t / T
    im = Image.fromarray(img.astype(np.uint8)); zw, zh = int(W * z), int(H * z)
    return im.resize((zw, zh), Image.BICUBIC).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))

saida = Path(sys.argv[2])
if len(sys.argv) > 3: quadro(0.5).save(sys.argv[3])
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for i in range(int(T * FPS)):
    t = i / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
