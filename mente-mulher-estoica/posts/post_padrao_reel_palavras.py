"""POST PADRÃO em Reels 9:16 com as palavras "salpicando" (pedido da Simone em 23/12/2026).
O 1º parágrafo já aparece inteiro no quadro zero (gancho); os seguintes entram palavra por palavra.

    python3 post_padrao_reel_palavras.py foto_perfil.jpg frase.json saida.mp4   # a foto nunca vai para o repositório
"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import post_padrao as pp, midia

GANCHO, PALAVRA, FADE, SEGURA = 3.0, 0.45, 0.25, 4.0

def parcial(c, k_par, n_pal):
    """Parágrafos 0..k_par-1 inteiros; no k_par, só as n_pal primeiras palavras (linhas mantidas)."""
    ps = []
    for k, p in enumerate(c['paragrafos']):
        if k < k_par: ps.append(p); continue
        if k > k_par: ps.append([''] * len(p)); continue
        resto, novo = n_pal, []
        for l in p:
            w = l.split(); novo.append(' '.join(w[:max(0, resto)])); resto -= len(w)
        ps.append(novo)
    return dict(c, paragrafos=ps)

def main(foto, c, saida):
    passos = [(1, 0)]
    for k in range(1, len(c['paragrafos'])):
        n = sum(len(l.split()) for l in c['paragrafos'][k])
        passos += [(k, j) for j in range(1, n + 1)]
    quadros = [np.asarray(pp.vertical(pp.card(foto, parcial(c, k, j), fonte=False)), dtype=np.float32) for k, j in passos]
    quadros.append(np.asarray(pp.vertical(pp.card(foto, c)), dtype=np.float32))
    inicio = [0.0] + [GANCHO + i * PALAVRA for i in range(len(quadros) - 1)]
    T = inicio[-1] + SEGURA; fps = midia.FPS
    g = midia.gravador(saida, estatico=False)
    for i in range(int(T * fps)):
        t = i / fps
        k = max(j for j, s in enumerate(inicio) if s <= t)
        a = min(1.0, (t - inicio[k]) / FADE) if k > 0 else 1.0
        fr = quadros[k] if a >= 1 else quadros[k - 1] * (1 - a) + quadros[k] * a
        im = Image.fromarray(fr.astype(np.uint8))
        z = 1 + 0.04 * t / T
        w, h = im.size; cw, ch = w / z, h / z
        im = im.crop(((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)).resize((w, h), Image.BICUBIC)
        g.stdin.write(im.tobytes())
    g.stdin.close(); g.wait(); print('ok', saida, round(T, 1), 's')

if __name__ == '__main__':
    main(sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3])
