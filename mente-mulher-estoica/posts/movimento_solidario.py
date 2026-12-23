"""Post 4:5 "Empatia solidária" (movimento solidário) (apresentação do propósito da página).
Foto profissional da Simone em P&B na parte de baixo, sem alterar o rosto; texto no espaço negativo de cima.
    python3 movimento_solidario.py foto_pb.jpg saida.jpg   # a foto nunca vai para o repositório
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import estilo
W, H, Y0 = 1080, 1350, 300
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)
CREME, G = (236, 230, 218), estilo.DOURADO
foto = Image.open(sys.argv[1]).convert('RGB').resize((W, W), Image.LANCZOS)
im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(foto, (0, Y0))
a = np.asarray(im).astype(float)
ys = np.arange(H)[:, None, None]
topo = np.clip((ys - Y0) / 380, 0, 1) ** 1.6          # fade do preto para a foto, sem emenda
base = 1 - 0.8 * np.clip((ys - (H - 220)) / 220, 0, 1)  # escurece o rodapé para o texto
a = np.where(ys < Y0, a, a * topo) * base
im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
def linhas(ls, y, f, cor, lh):
    for l in ls:
        assert d.textlength(l, font=f) < W - 140, l
        d.text((W // 2, y), l, font=f, fill=cor, anchor='ma'); y += lh
    return y
y = linhas(['Você sabe o que é', 'empatia solidária?'], 70, ebg('Medium', 72), CREME, 88)
y = linhas(['Não é só entender a dor do outro.', 'É se mover para contribuir.'], y + 30, ebg('Italic', 44), CREME, 56)
y = linhas(['Esse é um dos motivos pelos quais estou aqui.'], y + 20, ebg('Regular', 36), CREME, 50)
d.text((W // 2, H - 60), 'Leia a legenda  ·  @mente_mulher_estoica', font=ebg('Regular', 32), fill=G, anchor='ms')
im.save(sys.argv[2], quality=95); print('ok', y)
