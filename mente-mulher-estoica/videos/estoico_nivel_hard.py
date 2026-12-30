"""Montagem "Estoico nível hard" sobre vídeo de terceiro (dança na rua).
Vídeo original: @luanbazilioo (TikTok), crédito na tela e na legenda.
Base: Epicteto, Manual, 13 (tradução livre).
Uso: python3 estoico_nivel_hard.py video_original.mp4 saida.mp4 [capa.png]
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H, FPS = 1080, 1920, 30
B, G = estilo.BRANCO, estilo.DOURADO
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.3): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.25): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
orig, saida = Path(sys.argv[1]), Path(sys.argv[2]); capa = Path(sys.argv[3]) if len(sys.argv) > 3 else None
TRECHOS = [(0.0, 5.8), (11.0, 17.9), (44.7, 47.8), (81.4, 88.5)]   # só cenas dele, cortes do original
T = sum(b - a for a, b in TRECHOS)

def ler(a, b):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', str(orig),
                          '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n: break
        yield Image.frombuffer('RGB', (W, H), buf)

def bloco(im, linhas, y, a):
    """Linhas centralizadas com sombra suave para ler sobre a rua."""
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for s, f, cor, dy in linhas:
        d.text((W / 2, y + dy), s, font=f, fill=(0, 0, 0, 200), anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0, 200))
    lay = lay.filter(ImageFilter.GaussianBlur(9))
    d = ImageDraw.Draw(lay)
    for s, f, cor, dy in linhas:
        d.text((W / 2, y + dy), s, font=f, fill=cor + (255,), anchor='mm')
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def sobrepor(im, t):
    im = im.convert('RGBA')
    esc = ap(t, 15.8, 0.6) * 0.55
    if esc > 0: im = Image.alpha_composite(im, Image.new('RGBA', im.size, (0, 0, 0, int(255 * esc))))
    im = bloco(im, [('Estoico', ebg('Medium', 96), B, 0), ('nível hard', ebg('Italic', 104), G, 105)], 330, 1 - ap(t, 3.3, 0.3))
    im = bloco(im, [('Todo mundo olhando...', ebg('Medium', 76), B, 0)], 330, jan(t, 3.6, 12.4))
    im = bloco(im, [('e ele nem aí.', ebg('Italic', 84), G, 0)], 430, jan(t, 7.0, 12.4))
    im = bloco(im, [('Ser diferente', ebg('Medium', 80), B, 0), ('também pede coragem.', ebg('Italic', 80), G, 95)], 330, jan(t, 12.6, 15.8))
    q = ap(t, 16.2, 0.5)
    im = bloco(im, [('“Se quer progredir,', ebg('Italic', 74), B, 0), ('aceite parecer tolo', ebg('Italic', 74), B, 90),
                    ('aos olhos dos outros.”', ebg('Italic', 74), B, 180),
                    ('Epicteto, Manual, 13 (tradução livre)', ebg('Italic', 36), G, 280)], 360, q)
    im = bloco(im, [('Vídeo: @luanbazilioo (TikTok)', estilo.sem_serifa(30, 500), B, 0)], 1560, 1.0)
    im = bloco(im, [('@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (200, 195, 188), 0)], 1640, 1.0)
    return im.convert('RGB')

ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
t = 0.0; primeiro = True
for a, b in TRECHOS:
    for fr in ler(a, b):
        if t >= T: break
        im = sobrepor(fr, t)
        if primeiro and capa: im.save(capa); primeiro = False
        ff.stdin.write(estilo.para_bytes(np.asarray(im, np.float32) * cl((T - t) / 0.4)))
        t += 1 / FPS
ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
print('ok', saida, round(t, 2))
