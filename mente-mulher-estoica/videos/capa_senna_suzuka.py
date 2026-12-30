"""Capa do reel Senna em Suzuka (modelo da série: serifa maiúscula entre linhas douradas,
foto em moldura dourada fina, @ embaixo). Tudo dentro do recorte 3:4 da grade (y 240 a 1680).
Uso: python3 capa_senna_suzuka.py video.mp4 saida.png [segundo]"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from pathlib import Path
import estilo

W, H = 1080, 1920
FON = Path(__file__).parent / 'fontes'
SER = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Medium.ttf'), s)
ITA = lambda s: ImageFont.truetype(str(FON / 'EBGaramond-Italic.ttf'), s)
G = estilo.DOURADO

cap = cv2.VideoCapture(sys.argv[1])
cap.set(cv2.CAP_PROP_POS_MSEC, float(sys.argv[3] if len(sys.argv) > 3 else 0.3) * 1000)
ok, fr = cap.read()
v = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
g = ImageOps.autocontrast(v.convert('L'), cutoff=1)
v = ImageOps.colorize(g, (28, 20, 12), (236, 214, 178), mid=(130, 104, 72))

# fundo: o próprio quadro, ampliado, desfocado e escuro
f = v.resize((W, int(W * v.height / v.width)))
f = f.resize((int(f.width * H / f.height * 1.0) if f.height < H else f.width, H))
f = f.crop(((f.width - W) // 2, 0, (f.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(28))
img = Image.blend(Image.new('RGB', (W, H), (12, 10, 8)), f, 0.30)
d = ImageDraw.Draw(img)

def centro(y, s, fnt, cor):
    w = d.textlength(s, font=fnt)
    d.text(((W - w) / 2, y), s, font=fnt, fill=cor)

# título entre linhas douradas
d.line((300, 300, 780, 300), fill=G, width=2)
centro(325, 'CORAGEM NÃO É', SER(82), (245, 241, 233))
centro(420, 'NÃO SENTIR MEDO.', SER(82), (245, 241, 233))
d.line((300, 535, 780, 535), fill=G, width=2)
centro(560, 'É sentir e ir mesmo assim.', ITA(52), G)

# foto em moldura dourada fina
fw, fh = 860, 860
foto = ImageOps.fit(v, (fw, fh), Image.LANCZOS, centering=(0.5, 0.55))
fx, fy = (W - fw) // 2, 680
sombra = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sombra).rectangle((fx + 10, fy + 16, fx + fw + 10, fy + fh + 16), fill=(0, 0, 0, 150))
img = Image.alpha_composite(img.convert('RGBA'), sombra.filter(ImageFilter.GaussianBlur(14))).convert('RGB')
img.paste(foto, (fx, fy))
d = ImageDraw.Draw(img)
d.rectangle((fx - 12, fy - 12, fx + fw + 12, fy + fh + 12), outline=G, width=2)

estilo.texto_espacado(d, (W / 2, 1600), 'AYRTON SENNA · SUZUKA', estilo.sem_serifa(26, 500), (215, 205, 190), 6)
estilo.texto_espacado(d, (W / 2, 1650), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 600), G, 6)
img.save(sys.argv[2])
