"""Reel 'lista digitada' no padrão visual 056 (referências de design, 10/12/2026).
Fundo dourado com textura e luz em movimento, título serifado grande, cada item numa caixa
de contorno fino, digitado letra a letra, linha vertical com bolinha marcando o item atual,
assinatura espaçada no rodapé. Título visível desde o quadro zero.
Uso: python3 reel_lista_digitada.py roteiro.json saida.mp4"""
import sys, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent)); import estilo
W, H, FPS = 1080, 1920, 30
CPS, PAUSA, SEGURA = 30, 0.35, 5.0
BX0, BX1 = 110, 945            # caixas longe dos ícones do Reels
c = json.loads(Path(sys.argv[1]).read_text())
CANVAS = Path('/mnt/skills/examples/canvas-design/canvas-fonts')
F = lambda n, t: ImageFont.truetype(str(estilo.FONTES / n), t)
fT = F('PlayfairDisplay.ttf', 118); fT2 = F('Poppins-Light.ttf', 40); fT3 = F('PlayfairDisplay-Italic.ttf', 46)
fi = F('Poppins-Light.ttf', 31)
fA = ImageFont.truetype(str(CANVAS / 'InstrumentSans-Bold.ttf'), 26)
fA2 = ImageFont.truetype(str(CANVAS / 'InstrumentSans-Regular.ttf'), 26)
BR = (252, 247, 238)
# fundo: degradê caramelo/dourado com granulado
rng = np.random.default_rng(5)
BW, BH = 1300, 2200
yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
t_ = np.clip((xx / BW) * 0.55 + (1 - yy / BH) * 0.45, 0, 1)[..., None]
esc, cla = np.array([118, 80, 45], np.float32), np.array([196, 156, 102], np.float32)
base = esc + (cla - esc) * t_
base += 28 * np.exp(-((xx - 1000) ** 2 + (yy - 500) ** 2) / (2 * 520 ** 2))[..., None] * np.array([1, .85, .6])
base += rng.normal(0, 5, (BH, BW, 1))
base = np.clip(base, 0, 255).astype(np.uint8)
# quebra das linhas de cada item
tmp = ImageDraw.Draw(Image.new('RGB', (9, 9)))
PAD, LH = 22, 44
itens = []
for i, it in enumerate(c['itens'], 1):
    pal, ls, at = f'{i}. {it}'.split(' '), [], ''
    for p in pal:
        t = (at + ' ' + p).strip()
        if tmp.textlength(t, font=fi) > BX1 - BX0 - 2 * PAD: ls.append(at); at = '     ' + p
        else: at = t
    ls.append(at); itens.append(ls)
GAP, y = 14, 580
caixas = []
for ls in itens:
    h = len(ls) * LH + 2 * PAD - 8
    caixas.append((y, h)); y += h + GAP
assert y < 1600, f'lista longa demais ({y})'
# tempos: cada item começa depois do anterior terminar
ini, t0 = [], 0.8
for ls in itens:
    ini.append(t0); t0 += sum(len(l) for l in ls) / CPS + PAUSA
dur = t0 + SEGURA
n = int(dur * FPS)
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', sys.argv[2]]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
def espaco(d, x, y, s, f, fill, sp=6):
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
    return x
for k in range(n):
    t = k / FPS
    ox, oy = int(120 + 100 * np.sin(t / 4)), int(150 - 120 * t / dur)
    im = Image.fromarray(base[oy:oy + H, ox:ox + W]).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # título
    d.text((BX0 - 30, 300), c['titulo'][0], font=fT, fill=BR)
    x2 = BX0 - 26
    d.text((x2, 450), c['titulo'][1], font=fT2, fill=BR)
    d.text((x2 + d.textlength(c['titulo'][1] + ' ', font=fT2), 442), c['titulo'][2], font=fT3, fill=BR)
    # linha vertical
    d.line((BX0 - 40, caixas[0][0], BX0 - 40, caixas[-1][0] + caixas[-1][1]), fill=(252, 247, 238, 150), width=2)
    atual = max([i for i, s in enumerate(ini) if t >= s] or [0])
    for i, (ls, (by, bh)) in enumerate(zip(itens, caixas)):
        if t < ini[i]: continue
        a = min(1, (t - ini[i]) / 0.25)
        d.rectangle((BX0, by, BX1, by + bh), fill=(60, 38, 20, int(55 * a)), outline=(252, 247, 238, int(230 * a)), width=2)
        resta = int((t - ini[i]) * CPS); yl = by + PAD - 6
        for l in ls:
            if resta <= 0: break
            s = l[:resta]; resta -= len(l)
            d.text((BX0 + PAD, yl), s, font=fi, fill=BR)
            if resta < 0 and int(t * 2.5) % 2 == 0:
                xc = BX0 + PAD + d.textlength(s, font=fi) + 3; d.line((xc, yl + 6, xc, yl + 42), fill=BR, width=2)
            yl += LH
    by, bh = caixas[atual]; cy = by + bh / 2
    d.ellipse((BX0 - 52, cy - 12, BX0 - 28, cy + 12), fill=BR)
    # assinatura espaçada
    sw = sum(d.textlength(ch, font=fA) + 6 for ch in 'MENTE MULHER ') + sum(d.textlength(ch, font=fA2) + 6 for ch in 'ESTOICA')
    xs = (W - sw) / 2
    xs = espaco(d, xs, 1660, 'MENTE MULHER ', fA, BR); espaco(d, xs, 1660, 'ESTOICA', fA2, BR)
    im = Image.alpha_composite(im, ov).convert('RGB')
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print('ok', round(dur, 1), 's')
