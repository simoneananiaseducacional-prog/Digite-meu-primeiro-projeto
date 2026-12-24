"""Reel "Deu certo, [música]": vídeo da Simone sem som, título fixo no alto e as lições
aparecendo uma de cada vez (texto dela; a música entra no Instagram). Registro 057:
com música conhecida, mais tempo de leitura. O quadro zero já mostra título e 1ª frase.

    python3 reel_licoes_musica.py video.mp4 frases/AAAA-MM-DD-x.json saida.mp4
"""
import sys, json, textwrap
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import estilo, midia
W, H, FPS = estilo.LARGURA, estilo.ALTURA, estilo.FPS
FADE = 0.6
bebas = ImageFont.truetype(str(estilo.FONTES / 'BebasNeue-Regular.ttf'), 92)
ital = ImageFont.truetype(str(estilo.FONTES / 'PlayfairDisplay-Italic.ttf'), 58)
arroba = ImageFont.truetype(str(estilo.FONTES / 'PlayfairDisplay-Italic.ttf'), 34)

def camada(texto, titulo, n_titulo=2):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 300
    for l in titulo:
        d.text((W // 2, y), l, font=bebas, fill=estilo.DOURADO + (255,), anchor='ma',
               stroke_width=2, stroke_fill=(0, 0, 0, 140)); y += 96
    y = 300 + 96 * n_titulo + 40
    if texto:
        for l in textwrap.wrap(texto, 26):
            d.text((W // 2, y), l, font=ital, fill=(255, 255, 255, 255), anchor='ma',
                   stroke_width=2, stroke_fill=(0, 0, 0, 160)); y += 74
    return im

def sombra():
    a = np.zeros((H, 1), np.float32); a[:1100, 0] = np.linspace(0.55, 0, 1100)
    return a[:, :, None]

def main(video, c, saida):
    T = midia.duracao(video); n = len(c['frases']); dur = T / n
    base = np.asarray(camada('', c['titulo']), np.float32) / 255
    fr = [np.asarray(camada(x, [], len(c['titulo'])), np.float32) / 255 for x in c['frases']]
    arr = Image.new('RGBA', (W, H)); ImageDraw.Draw(arr).text((W // 2, H - 260), '@mente_mulher_estoica',
        font=arroba, fill=(255, 255, 255, 200), anchor='ma', stroke_width=1, stroke_fill=(0, 0, 0, 120))
    arr = np.asarray(arr, np.float32) / 255
    sb = sombra(); L = midia.leitor(video); g = midia.gravador(saida, estatico=False); i = 0
    while True:
        raw = L.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        img = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        img *= 1 - sb
        t = i / FPS; k = min(int(t / dur), n - 1); dt = t - k * dur
        a = 1.0 if k == 0 and dt < FADE else min(1.0, dt / FADE, (dur - dt) / FADE if k < n - 1 else 1.0)
        for lay, al in ((base, 1.0), (arr, 1.0), (fr[k], max(a, 0))):
            m = lay[:, :, 3:] * al; img = img * (1 - m) + lay[:, :, :3] * m
        g.stdin.write((img * 255).astype(np.uint8).tobytes()); i += 1
    g.stdin.close(); g.wait(); print('ok', saida, round(T, 1), 's', round(dur, 1), 's/frase')

if __name__ == '__main__':
    main(sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3])
