"""Reel 9:16 do manifesto (posts/manifesto.py, versão só texto): abertura visível no quadro zero, zoom lento desde o início,
itens entrando um por um com tempo de leitura, fecho e Sêneca (Cartas a Lucílio, 113) no fim. 22 s.
Uso: python3 manifesto_reel.py saida.mp4 [capa.png]
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/posts')
import estilo, midia
from manifesto import desenhar_texto, ITENS
from PIL import Image
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 22.0
ENTRADAS = [0.6 + 1.6 * k for k in range(len(ITENS))] + [14.0]   # itens e, por último, o fecho
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)
kw = dict(h=H, topo=330, fim=H - 300)
etapas = [np.asarray(desenhar_texto(n, False, **kw), np.float32) for n in range(len(ITENS) + 1)] + \
         [np.asarray(desenhar_texto(len(ITENS), True, **kw), np.float32)]

def quadro(t):
    k = sum(1 for e in ENTRADAS if t >= e)
    img = etapas[k]
    if k >= 1:
        p = sv((t - ENTRADAS[k - 1]) / 0.6); img = etapas[k - 1] * (1 - p) + etapas[k] * p
    z = 1 + 0.035 * t / T
    im = Image.fromarray(img.astype(np.uint8)); zw, zh = int(W * z), int(H * z)
    return im.resize((zw, zh), Image.BICUBIC).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))

saida = Path(sys.argv[1])
if len(sys.argv) > 2: quadro(T - 1).save(sys.argv[2])
ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
for i in range(int(T * FPS)):
    t = i / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
