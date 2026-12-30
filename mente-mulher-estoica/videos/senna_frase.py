"""Reel Senna, uma foto + uma frase (mesmo formato do Senna de 161 mil visualizações: sépia, zoom lento, frase em 2 linhas).
Contexto: Spa, 1992, Senna parou o carro para socorrer Érik Comas (ver pesquisas/2026-11-28-senna-era-estoico.md).
Foto: Instituto Ayrton Senna, CC BY 2.0, Wikimedia Commons. Sem áudio: a música entra no Instagram.
Uso: python3 senna_frase.py saida.mp4 capa.png ["linha 1" "linha 2"] [foto] [crédito] ["contexto linha 1|linha 2"]
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageOps, ImageFilter
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 14.0
a = sys.argv[1:]
saida, capa = Path(a[0]), Path(a[1])
L1, L2 = (a[2], a[3]) if len(a) > 3 else ('A corrida podia esperar.', 'Uma vida, não.')
FOTO = Path(a[4]) if len(a) > 4 else Path(__file__).parent.parent / 'posts' / 'fotos_terceiros' / 'senna_instituto.jpg'
CTX = a[6].split('|') if len(a) > 6 else []
CRED = a[5] if len(a) > 5 else 'Foto: Instituto Ayrton Senna, CC BY 2.0'

def sepia(im):
    g = ImageOps.autocontrast(im.convert('L'), cutoff=1)
    return ImageOps.colorize(g, (28, 20, 12), (236, 214, 178), mid=(130, 104, 72))
f = Image.open(FOTO).convert('RGB')
esc = max(W / f.width, H / f.height)
f = sepia(f.resize((round(f.width * esc), round(f.height * esc)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6)))
f = f.crop(((f.width - W) // 2, 0, (f.width - W) // 2 + W, H))
# vinheta e escurecido embaixo para a frase
yy, xx = np.mgrid[0:H, 0:W]
vin = 1 - 0.45 * (((xx - W / 2) / (W / 1.1)) ** 2 + ((yy - H * 0.42) / (H / 1.2)) ** 2)
baixo = 1 - 0.55 * np.clip((yy - H * 0.5) / (H * 0.35), 0, 1)
BASE = np.asarray(f, np.float32) * (vin * baixo)[..., None]
BASE = Image.fromarray(np.clip(estilo.granulado(BASE, 5.0), 0, 255).astype(np.uint8))

def ap(t, t0, d=0.6): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
F1, F2 = estilo.playfair(74), estilo.playfair(74, italica=True)
CREME, OURO = (240, 232, 218), (214, 186, 140)

def quadro(t):
    k = 1.02 + 0.08 * (t / T)
    w, h = W / k, H / k
    im = BASE.crop(((W - w) / 2, (H - h) * 0.35, (W + w) / 2, (H - h) * 0.35 + h)).resize((W, H), Image.BICUBIC).convert('RGBA')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a1, a2 = 1.0, ap(t, 1.2, 0.7)   # 1ª linha já no quadro zero
    for j, c in enumerate(CTX):
        d.text((W / 2, 1150 + j * 46), c, font=estilo.sem_serifa(32, 400), fill=(232, 222, 205, 235), anchor='mm')
    d.text((W / 2, 1300), L1, font=F1, fill=CREME + (int(255 * a1),), anchor='mm')
    d.text((W / 2, 1400 + 12 * (1 - a2)), L2, font=F2, fill=OURO + (int(255 * a2),), anchor='mm')
    estilo.texto_espacado(d, (W / 2, 1560), 'MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 400), (225, 215, 198, 190), 6)
    d.line([(130, 1560), (285, 1560)], fill=(225, 215, 198, 120), width=2)
    d.line([(795, 1560), (950, 1560)], fill=(225, 215, 198, 120), width=2)
    d.text((W / 2, 1625), CRED, font=estilo.sem_serifa(20, 400), fill=(200, 190, 175, 120), anchor='mm')
    return Image.alpha_composite(im, lay).convert('RGB')

quadro(3.0).save(capa)
mudo = saida.with_suffix('.mudo.mp4')
ff = midia.gravador(mudo, estatico=False)
for k in range(int(T * FPS)):
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(k / FPS), np.float32)))
ff.stdin.close(); ff.wait()
midia.juntar_audio(mudo, saida)
print('ok', saida)
