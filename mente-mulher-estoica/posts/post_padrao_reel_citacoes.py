"""Várias citações no POST PADRÃO em Reels 9:16 (pedido da Simone em 24/12/2026).
O cabeçalho (foto, nome, @) e a caixa dourada ficam parados; só a citação e a fonte trocam, em fade.
Tempo de leitura: 1,8 s + 0,04 s por letra, no mínimo 4 s. O quadro zero já mostra a 1ª citação.

    python3 post_padrao_reel_citacoes.py foto_perfil.jpg frases/AAAA-MM-DD-citacoes.json saida.mp4
JSON: {"citacoes": [{"paragrafos": [[linhas]], "fonte": ["Autor", "Obra, ref."]}, ...]}
"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import post_padrao as pp, midia
FADE = 0.5

def main(foto, c, saida):
    qs = [np.asarray(pp.vertical(pp.card(foto, x)), dtype=np.float32) for x in c['citacoes']]
    dur = [max(4.0, 1.8 + 0.04 * sum(len(l) for p in x['paragrafos'] for l in p)) for x in c['citacoes']]
    dur[-1] += 1.0
    ini = np.cumsum([0] + dur[:-1]); T = sum(dur); fps = midia.FPS
    g = midia.gravador(saida, estatico=False)
    for i in range(int(T * fps)):
        t = i / fps; k = int(np.searchsorted(ini, t, side='right') - 1)
        a = min(1.0, (t - ini[k]) / FADE) if k > 0 else 1.0
        fr = qs[k] if a >= 1 else qs[k - 1] * (1 - a) + qs[k] * a
        im = Image.fromarray(fr.astype(np.uint8)); z = 1 + 0.04 * t / T
        w, h = im.size; cw, ch = w / z, h / z
        im = im.crop(((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)).resize((w, h), Image.BICUBIC)
        g.stdin.write(im.tobytes())
    g.stdin.close(); g.wait(); print('ok', saida, round(T, 1), 's')

if __name__ == '__main__':
    main(sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3])
