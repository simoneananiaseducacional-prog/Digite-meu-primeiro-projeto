"""Reel de citações em faixa de papel claro sobre fundo preto (modelo visto em 23/12/2026).
Uma citação por vez, com o autor em versalete embaixo; o @ da página fica abaixo da faixa.
Tempo de leitura: 1,8 s + 0,04 s por letra, no mínimo 4 s (regra de 21/12).

    python3 reel_citacoes_papel.py frases/AAAA-MM-DD-citacoes-papel.json saida.mp4
"""
import sys, json, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import estilo, midia
W, H = 1080, 1920
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)
TINTA, PAPEL = (28, 26, 24), (226, 222, 214)
FADE = 0.4

def papel(w, h, seed=7):
    r = np.random.default_rng(seed)
    base = np.ones((h, w, 3), np.float32) * PAPEL
    base += r.normal(0, 5, (h, w, 1))
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    d = ImageDraw.Draw(im)
    for _ in range(260):   # fibras e pontinhos do papel
        x, y = r.integers(0, w), r.integers(0, h); c = int(r.integers(120, 190))
        d.point((x, y), fill=(c, c - 4, c - 8))
    return im

def quadro(c, n):
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    f = ebg('Regular', 70); linhas = textwrap.wrap(c['texto'], 24)
    while max(d.textlength(l, font=f) for l in linhas) > W - 140:
        f = ebg('Regular', f.size - 4)
    LH = int(f.size * 1.18); fa = ebg('Medium', 34)
    bh = len(linhas) * LH + 200; by = (H - bh) // 2 - 40
    im.paste(papel(W, bh, seed=n), (0, by)); d = ImageDraw.Draw(im)
    y = by + 70
    for l in linhas:
        d.text((W // 2, y), l, font=f, fill=TINTA, anchor='ma'); y += LH
    autor = ' '.join(c['autor'])   # espaçado como versalete
    d.text((W // 2, y + 30), autor, font=fa, fill=(70, 66, 62), anchor='ma')
    d.text((W // 2, by + bh + 60), '@mente_mulher_estoica', font=ebg('Italic', 36), fill=(150, 146, 140), anchor='ma')
    return np.asarray(im, dtype=np.float32)

def main(c, saida):
    qs = [quadro(x, i) for i, x in enumerate(c['citacoes'])]
    dur = [max(4.0, 1.8 + 0.04 * len(x['texto'])) for x in c['citacoes']]
    ini = np.cumsum([0] + dur[:-1]); T = sum(dur); fps = midia.FPS
    g = midia.gravador(saida, estatico=False)
    for i in range(int(T * fps)):
        t = i / fps; k = int(np.searchsorted(ini, t, side='right') - 1)
        dt = t - ini[k]   # passa pelo preto entre uma citação e outra
        a = 1.0 if k == 0 and dt < FADE else min(1.0, dt / FADE, (dur[k] - dt) / FADE if k < len(qs) - 1 else 1.0)
        fr = qs[k] * max(0.0, a)
        im = Image.fromarray(fr.astype(np.uint8)); z = 1 + 0.03 * (t - ini[k]) / dur[k]
        cw, ch = W / z, H / z
        im = im.crop(((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2)).resize((W, H), Image.BICUBIC)
        g.stdin.write(im.tobytes())
    g.stdin.close(); g.wait(); print('ok', saida, round(T, 1), 's')

if __name__ == '__main__':
    main(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2])
