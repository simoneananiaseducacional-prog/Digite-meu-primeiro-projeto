"""Montagem "vídeo em cima, foto embaixo": vídeo de outro criador (com crédito) no alto e a foto da Simone
embaixo, apontando para ele. Rótulo no topo desde o quadro zero e citação no fim, sobre a foto.
A foto e o vídeo ficam fora do repositório.
Uso: python3 video_em_cima.py video.mp4 foto.png saida.mp4 capa.png [foco_x 0-1] [cortar_em_s]
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS = 1080, 1920, 30
FT = Path(__file__).with_name('fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.5): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
a = sys.argv[1:]
video, foto, saida, capa = Path(a[0]), Path(a[1]), Path(a[2]), Path(a[3])
FX = float(a[4]) if len(a) > 4 else 0.5
T = min(midia.duracao(video), float(a[5])) if len(a) > 5 else midia.duracao(video)   # corta o encerramento do criador
TOPO, VH = 330, 608                 # vídeo 16:9 ocupa 1080x608
FY = TOPO + VH                      # foto começa aqui
FH = H - FY
DOURADO, BRANCO = estilo.DOURADO, (245, 240, 230)

f = Image.open(foto).convert('RGB')
esc = FH * 1.08 / f.height
f = f.resize((round(f.width * esc), round(f.height * esc)), Image.LANCZOS)
FOTO = f

def foto_quadro(t):
    k = 1.0 + 0.06 * (t / T)
    w, h = W / k, FH / k
    cx = min(max(FX * FOTO.width, w / 2), FOTO.width - w / 2)
    y0 = (FOTO.height - h) * 0.3
    return FOTO.crop((cx - w / 2, y0, cx + w / 2, y0 + h)).resize((W, FH), Image.BICUBIC)

pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(video), '-vf', f'scale={W}:{VH},fps={FPS}',
                       '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
CIT = [('Podes deixar a vida a qualquer momento.', 'r'), ('Que isso guie o que fazes,', 'i'),
       ('dizes e pensas.', 'i')]
T_CIT = T - 6.5

def quadro(t, vq):
    im = Image.new('RGB', (W, H), (12, 12, 12))
    im.paste(vq, (0, TOPO))
    im.paste(foto_quadro(t), (0, FY))
    im = im.convert('RGBA')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # gancho em "você" (aprendizado 043: conceito abstrato rende menos); memento mori pequeno acima
    d.text((W / 2, 70), 'MEMENTO MORI', font=estilo.sem_serifa(26, 500), fill=(200, 190, 175, 220), anchor='mm')
    d.text((W / 2, 150), 'Você não vai ter', font=ebg('Regular', 76), fill=BRANCO + (255,), anchor='mm')
    d.text((W / 2, 245), 'outra vida.', font=ebg('Italic', 88), fill=DOURADO + (255,), anchor='mm')
    d.text((W - 30, TOPO + VH - 22), 'vídeo: @erickalencar', font=estilo.sem_serifa(22, 500),
           fill=(255, 255, 255, 200), anchor='rm', stroke_width=2, stroke_fill=(0, 0, 0, 160))
    ac = ap(t, T_CIT, 0.8)
    if ac > 0:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        for y in range(FY, H):
            dg.line([(0, y), (W, y)], fill=(0, 0, 0, int(200 * ac * cl((y - FY) / 500))))
        lay = Image.alpha_composite(g, lay); d = ImageDraw.Draw(lay)
        y = 1560
        for j, (s, e) in enumerate(CIT):
            aj = ap(t, T_CIT + 0.4 * j, 0.6)
            fz = ebg('Italic', 58) if e == 'i' else ebg('Regular', 54)
            d.text((W / 2, y + 12 * (1 - aj)), s, font=fz, fill=(DOURADO if e == 'i' else BRANCO) + (int(255 * aj),), anchor='mm',
                   stroke_width=2, stroke_fill=(0, 0, 0, int(160 * aj)))
            y += 72
        d.text((W / 2, y + 10), 'Marco Aurélio, Meditações, 2.11', font=ebg('Italic', 34),
               fill=(225, 215, 198, int(230 * ap(t, T_CIT + 1.6))), anchor='mm')
    estilo.texto_espacado(d, (W / 2, 1870), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 500), (240, 235, 225, 190), 6)
    return Image.alpha_composite(im, lay).convert('RGB')

mudo = saida.with_suffix('.mudo.mp4')
ff = midia.gravador(mudo, estatico=False)
NMAX = int(T * FPS)
n = W * VH * 3; k = 0; ult = None
while True:
    b = pr.stdout.read(n)
    if len(b) < n or k >= NMAX: break
    ult = Image.frombytes('RGB', (W, VH), b)
    q = quadro(k / FPS, ult)
    if k == int(1.0 * FPS): q.save(capa)
    ff.stdin.write(q.tobytes()); k += 1
ff.stdin.close(); ff.wait()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(mudo), '-i', str(video), '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={T - 0.8:.2f}:d=0.8', '-shortest', str(saida)], check=True)
print('ok', saida, f'{k / FPS:.1f}s')
