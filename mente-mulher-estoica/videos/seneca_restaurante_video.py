"""Reel "Sêneca vendo o século XXI" com os vídeos animados pela Simone (CapCut AI).
v1 = Sêneca chocado (5 s), v2 = mão na testa (8 s). Os vídeos ficam fora do repositório.
Zoom mínimo de 1.12 corta a marca d'água do canto superior esquerdo.
Texto em estilo meme (sem serifa pesada, contorno) + citação em serifa itálica.
Base: Sêneca, Cartas a Lucílio, 2.2 ("Nusquam est qui ubique est").
Uso: python3 seneca_restaurante_video.py v1.mov v2.mov saida.mp4 [capa.png] [t1,t2,... prévia]
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W, H, FPS = 1080, 1920, 30
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.25): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
AMARELO = (255, 214, 64)

v1, v2, saida = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
capa = Path(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] else None

def ler(p):
    pr = midia.leitor(p); n = W * H * 3; qs = []
    while True:
        b = pr.stdout.read(n)
        if len(b) < n: break
        qs.append(Image.frombytes('RGB', (W, H), b))
    return qs
Q1, Q2 = ler(v1), ler(v2)
D1, D2 = len(Q1) / FPS, len(Q2) / FPS
CONGELA = 1.2                      # o choque fica parado um instante
T2 = D1 + CONGELA                  # início do vídeo 2
T = T2 + D2

def zoom(im, k, fy=0.5):
    w, h = W / k, H / k
    x0 = (W - w) / 2; y0 = min(max(fy * H - h / 2, 0), H - h)
    return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BICUBIC)

def base(t):
    if t < T2:
        im = Q1[min(int(t * FPS), len(Q1) - 1)]
        k = 1.12 + 0.06 * cl(t / T2)
    else:
        im = Q2[min(int((t - T2) * FPS), len(Q2) - 1)]
        k = 1.12 + 0.04 * cl((t - T2) / D2)
    out = zoom(im, k, 0.5)
    if T2 - 0.2 < t < T2 + 0.2:      # clarão curto na troca
        out = Image.blend(out, Image.new('RGB', (W, H), (255, 255, 255)), 0.35 * (1 - abs(t - T2) / 0.2))
    return out

FM = estilo.sem_serifa(64, 900)
FL = estilo.sem_serifa(58, 900)
def meme(im, s, y, a, cor=(255, 255, 255), f=FM, pop=True):
    """Texto de meme: branco com contorno preto, entra com um 'pulo'."""
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    esc = (0.8 + 0.2 * a + 0.08 * np.sin(np.pi * a)) if pop else 1.0
    fz = estilo.sem_serifa(int(f.size * esc), 900)
    d.text((W / 2, y), s, font=fz, fill=cor + (255,), anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def faixa(im, y0, y1, a):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for y in range(y0, y1):
        m = min(y - y0, y1 - y) / ((y1 - y0) / 2)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(175 * a * min(1, m * 1.6))))
    return Image.alpha_composite(im, lay)

def quadro(t):
    im = base(t).convert('RGBA')
    im = faixa(im, 90, 360, 1.0)
    # rótulo fixo desde o quadro zero
    d = ImageDraw.Draw(im)
    d.text((W / 2, 190), 'SÊNECA VENDO', font=FL, fill=(255, 255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    d.text((W / 2, 265), 'O SÉCULO XXI:', font=FL, fill=AMARELO + (255,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    # parte 1: batidas curtas
    sai = 1 - ap(t, T2 - 0.35, 0.3)
    for i, (s, t0, cor) in enumerate([('Dois casais.', 0.0, None), ('Uma mesa.', 0.9, None),
                                      ('Quatro celulares.', 1.8, None), ('Nenhuma conversa.', 2.9, AMARELO)]):
        a = (1.0 if t0 == 0 else ap(t, t0, 0.25)) * sai
        im = meme(im, s, 1300 + i * 95, a, cor or (255, 255, 255), pop=t0 > 0)
    # parte 2: conselho em serifa, com fundo escuro suave
    a2 = ap(t, T2 + 0.4, 0.4)
    if a2 > 0:
        im = faixa(im, 1180, 1640, a2)
        im = meme(im, 'Conselho do filósofo:', 1260, a2, AMARELO, f=estilo.sem_serifa(46, 900), pop=False)
        a3 = ap(t, T2 + 1.2, 0.5)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for j, s in enumerate(['“Quem está em todo lugar', 'não está em lugar nenhum.”']):
            dl.text((W / 2, 1375 + j * 90 + 15 * (1 - a3)), s, font=ebg('Italic', 76), fill=(255, 255, 255, 255),
                    anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 255))
        dl.text((W / 2, 1565), 'Sêneca, Cartas a Lucílio, 2.2', font=ebg('Italic', 38),
                fill=(230, 222, 205, int(255 * ap(t, T2 + 2.4, 0.4))), anchor='mm')
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a3))))
        im = Image.alpha_composite(im, lay)
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1790), '@MENTE_MULHER_ESTOICA',
                          estilo.sem_serifa(26, 500), (255, 255, 255, 210), 6)
    return im.convert('RGB')

if capa: quadro(3.6).save(capa)
if len(sys.argv) > 5:
    for tt in [float(v) for v in sys.argv[5].split(',')]: quadro(tt).save(saida.with_name(f'sv_{tt:05.1f}.png'))
    sys.exit()
mudo = saida.with_suffix('.mudo.mp4')
ff = midia.gravador(mudo, estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(k / FPS), np.float32) * cl((T - k / FPS) / 0.3)))
ff.stdin.close(); ff.wait()
# áudio original dos dois vídeos, com uma pausa no congelamento, baixo para caber a música
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(mudo), '-i', str(v1), '-i', str(v2),
                '-filter_complex',
                f'[1:a]apad=pad_dur={CONGELA},afade=t=out:st={D1 - 0.3:.2f}:d=0.6[a1];'
                f'[a1][2:a]concat=n=2:v=0:a=1,volume=0.6,afade=t=out:st={T - 0.5:.2f}:d=0.5[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-shortest', str(saida)], check=True)
print('ok', saida, f'{T:.1f}s')
