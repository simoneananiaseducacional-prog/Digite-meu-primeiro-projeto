"""Reel 'lista digitada' (referência enviada pela Simone em 10/12/2026: modelo '12 coisas para lembrar').
Título visível desde o quadro zero, itens aparecendo letra a letra, fundo escuro com luz em movimento.
Uso: python3 reel_lista_digitada.py roteiro.json saida.mp4"""
import sys, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(Path(__file__).parent)); import estilo
W, H, FPS, X = 1080, 1920, 30, 90
CPS, SEGURA = 32, 5.0
c = json.loads(Path(sys.argv[1]).read_text())
F = lambda n, t: ImageFont.truetype(str(estilo.FONTES / n), t)
ft1, ft2, fi = F('PlayfairDisplay-Italic.ttf', 80), F('EBGaramond-Medium.ttf', 84), F('EBGaramond-Regular.ttf', 46)
CREME, G = (240, 233, 222), estilo.DOURADO
# fundo: escuro quente + luz suave que se move
rng = np.random.default_rng(3)
BW, BH = 1300, 2300
yy, xx = np.mgrid[0:BH, 0:BW]
base = np.zeros((BH, BW, 3), np.float32) + np.array([14, 11, 9], np.float32)
for cx, cy, r, k in [(950, 700, 700, 55), (300, 1700, 800, 30)]:
    base += k * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r ** 2))[..., None] * np.array([1.0, 0.8, 0.6])
base += rng.normal(0, 3, base.shape)
base = np.clip(base, 0, 255).astype(np.uint8)
# quebra de linha dos itens
tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
linhas = []  # (texto, numero_do_item)
for i, it in enumerate(c['itens'], 1):
    pal, atual = f'{i}. {it}'.split(' '), ''
    for p in pal:
        t = (atual + ' ' + p).strip()
        if tmp.textlength(t, font=fi) > W - 2 * X - 20: linhas.append(atual); atual = '    ' + p
        else: atual = t
    linhas.append(atual)
total = sum(len(l) for l in linhas)
dur = total / CPS + 1.0 + SEGURA
n = int(dur * FPS)
y0 = 700
assert y0 + len(linhas) * 66 < H - 330, 'lista longa demais'
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', sys.argv[2]]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for k in range(n):
    t = k / FPS
    ox, oy = int(110 + 90 * np.sin(t / 5)), int(190 - 150 * t / dur)
    im = Image.fromarray(base[oy:oy + H, ox:ox + W]); d = ImageDraw.Draw(im)
    d.text((X, 470), c['titulo'][0], font=ft1, fill=CREME)
    d.text((X, 560), c['titulo'][1], font=ft2, fill=CREME)
    d.line((X, 675, X + 440, 675), fill=G, width=3)
    resta = int(max(0, t - 0.8) * CPS)
    y = y0 + 40
    for l in linhas:
        if resta <= 0: break
        s = l[:resta]; resta -= len(l)
        d.text((X, y), s, font=fi, fill=CREME)
        if resta < 0 and int(t * 2) % 2 == 0:
            xx2 = X + d.textlength(s, font=fi) + 4; d.line((xx2, y + 8, xx2, y + 52), fill=CREME, width=3)
        y += 66
    d.text((X, H - 300), '@mente_mulher_estoica', font=F('EBGaramond-Italic.ttf', 38), fill=G)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print('ok', round(dur, 1), 's')
