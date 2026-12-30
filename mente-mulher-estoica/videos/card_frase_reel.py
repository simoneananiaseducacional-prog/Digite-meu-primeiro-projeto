"""Frase em card estilo tweet, 9:16, para story (PNG) e reel (MP4): foto de perfil, nome e @ visíveis no quadro zero,
frase entrando linha por linha (movimento desde o início), fecho com a referência estoica.
Frase: reescrita da Simone a partir de um texto viral sem autoria; ideia de Epicteto, Manual, 5.
Uso: python3 card_frase_reel.py foto_perfil.png saida.mp4 story.png [frase.json]   # a foto nunca vai para o repositório
Frases salvas em videos/frases/.
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 11.0
BR, CZ, G = (240, 240, 240), (140, 140, 140), estilo.DOURADO
LINHAS = [  # (texto, cor, pausa antes)
    ('A melhor coisa que aprendi', BR), ('este ano foi aceitar', BR), ('o que já aconteceu.', BR),
    ('', BR),
    ('Não posso mudar', BR), ('o que acontece.', BR),
    ('Mas posso escolher', G), ('como respondo.', G),
]
FONTE = 'Inspirado em Epicteto, Manual, 5'
ENTRADAS = [0.15, 0.55, 0.95, None, 2.4, 2.8, 4.2, 4.6, 6.0]   # a última é a fonte
if len(sys.argv) > 4:   # outra frase: JSON com linhas [[texto, "B"|"G"|"C"]], entradas e fonte
    import json
    _c = json.loads(Path(sys.argv[4]).read_text())
    LINHAS = [(t, {'B': BR, 'G': G, 'C': CZ}[c]) for t, c in _c['linhas']]
    ENTRADAS, FONTE = _c['entradas'], _c['fonte']
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)

foto = Image.open(sys.argv[1]).convert('RGB'); lado = min(foto.size)
foto = foto.crop(((foto.width - lado) // 2, (foto.height - lado) // 2, (foto.width + lado) // 2, (foto.height + lado) // 2))
av = foto.resize((150, 150), Image.LANCZOS)
m = Image.new('L', (600, 600), 0); ImageDraw.Draw(m).ellipse((0, 0, 599, 599), 255); m = m.resize((150, 150), Image.LANCZOS)
ft = estilo.sem_serifa(62, 500); PASSO = 84
bloco = 150 + 80 + len(LINHAS) * PASSO + 80
Y0 = (H - bloco) // 2 - 40; X = 100

base = Image.new('RGB', (W, H), (10, 10, 10)); d = ImageDraw.Draw(base)
base.paste(av, (X, Y0), m)
d.text((X + 180, Y0 + 52), 'Mente Mulher Estoica', font=estilo.sem_serifa(42, 700), fill=(245, 245, 245), anchor='lm')
d.text((X + 180, Y0 + 104), '@mente_mulher_estoica', font=estilo.sem_serifa(34, 400), fill=CZ, anchor='lm')
YT = Y0 + 150 + 80

def quadro(t):
    im = base.convert('RGBA')
    for k, (txt, cor) in enumerate(LINHAS):
        t0 = ENTRADAS[k]
        if not txt or t0 is None or t < t0: continue
        p = sv((t - t0) / 0.45)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((X, YT + k * PASSO + int(18 * (1 - p)) + 64), txt, font=ft, fill=cor + (int(255 * p),), anchor='ls')
        im = Image.alpha_composite(im, lay)
    pf = sv((t - ENTRADAS[-1]) / 0.6)
    if pf > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((X, YT + len(LINHAS) * PASSO + 70), FONTE, font=estilo.sem_serifa(32, 400), fill=CZ + (int(255 * pf),), anchor='ls')
        im = Image.alpha_composite(im, lay)
    return im.convert('RGB')

if __name__ == '__main__':
    saida = Path(sys.argv[2])
    if len(sys.argv) > 3: quadro(T).save(sys.argv[3])
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for i in range(int(T * FPS)):
        t = i / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
