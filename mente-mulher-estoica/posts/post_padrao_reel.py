"""POST PADRÃO em Reels 9:16 (Story/Reels), a partir do mesmo card de post_padrao.py.
Quadro zero já mostra a pergunta (gancho) com zoom lento; cada parágrafo entra em fade;
a fonte aparece no fim. Cada texto fica pelo menos 3 s na tela.

    python3 post_padrao_reel.py foto_perfil.jpg frase.json saida.mp4   # a foto nunca vai para o repositório
"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import post_padrao as pp, midia

ENTRA, FADE, SEGURA = 3.0, 0.8, 4.0   # s entre parágrafos, duração do fade, tempo final com a fonte

def main(foto, c, saida):
    n = len(c['paragrafos'])
    etapas = [np.asarray(pp.vertical(pp.card(foto, c, n_par=k, fonte=False)), dtype=np.float32) for k in range(1, n + 1)]
    etapas.append(np.asarray(pp.vertical(pp.card(foto, c)), dtype=np.float32))
    T = ENTRA * n + SEGURA; fps = midia.FPS; total = int(T * fps)
    g = midia.gravador(saida, estatico=False)
    for i in range(total):
        t = i / fps
        k = min(int(t // ENTRA), len(etapas) - 1)
        a = min(1.0, (t - k * ENTRA) / FADE) if k > 0 else 1.0
        fr = etapas[k] if a >= 1 else etapas[k - 1] * (1 - a) + etapas[k] * a
        im = Image.fromarray(fr.astype(np.uint8))
        z = 1 + 0.04 * t / T                     # zoom lento, movimento desde o quadro zero
        w, h = im.size; cw, ch = w / z, h / z
        im = im.crop(((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)).resize((w, h), Image.BICUBIC)
        g.stdin.write(im.tobytes())
    g.stdin.close(); g.wait(); print('ok', saida, f'{T:.0f}s')

if __name__ == '__main__':
    main(sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3])
