"""Story/Reel de frase grande (modelo "Meu lado tóxico", que a Simone chama de "o de fonte maior").
Fundo preto, "MENTE MULHER ESTOICA" espaçado em dourado com traço, frase grande em EB Garamond creme,
centralizada, e rodapé "Siga e seja uma mulher estoica." em itálico dourado + @.
Uso: python3 story_frase_grande.py saida.png "linha 1|linha 2" [--impacto]
     --impacto: Bebas Neue 150 em maiúsculas, empilhado (escolha da Simone em 27/12/2026, "Ser desejada é fácil...")
     (frase toda em branco e traço fino, EBGaramond-Regular: pedido da Simone em 27/12/2026; || deixa um espaço)
"""
import sys
from PIL import Image, ImageDraw, ImageFont
saida, texto = sys.argv[1], sys.argv[2]
from pathlib import Path
FD = str(Path(__file__).resolve().parent.parent / 'videos' / 'fontes') + '/'
W, H = 1080, 1920; FUNDO = (12, 11, 11); OURO = (196, 160, 98); CREME = (245, 241, 233)
img = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(img)
mont = ImageFont.truetype(FD + 'Montserrat.ttf', 36); mont.set_variation_by_axes([500])
cab = 'MENTE MULHER ESTOICA'; esp = 10
larg = sum(d.textlength(c, font=mont) for c in cab) + esp * (len(cab) - 1); x = (W - larg) / 2
for c in cab:
    d.text((x, 298), c, font=mont, fill=OURO, anchor='ls'); x += d.textlength(c, font=mont) + esp
d.line((W / 2 - 80, 330, W / 2 + 80, 330), fill=OURO, width=2)
f = ImageFont.truetype(FD + 'EBGaramond-Regular.ttf', 104); fi = ImageFont.truetype(FD + 'EBGaramond-Italic.ttf', 104)
impacto = '--impacto' in sys.argv
if impacto:
    f = fi = ImageFont.truetype(FD + 'BebasNeue-Regular.ttf', 150); texto = texto.upper()
linhas = texto.split('|'); PASSO = 150 if impacto else 125
y = 960 - (len(linhas) - 1) * PASSO / 2
for l in linhas:
    if l:
        ouro = l.startswith('*') and l.endswith('*')
        d.text((W / 2, y), l.strip('*'), font=fi if ouro else f, fill=OURO if ouro else CREME, anchor='mm')
    y += PASSO
d.text((W / 2, 1600), 'Siga e seja uma mulher estoica.', font=ImageFont.truetype(FD + 'EBGaramond-Italic.ttf', 55), fill=OURO, anchor='mm')
d.text((W / 2, 1680), '@mente_mulher_estoica', font=ImageFont.truetype(FD + 'EBGaramond-Italic.ttf', 40), fill=(210, 206, 198), anchor='mm')
assert all(d.textlength(l.strip('*'), font=f) < 1000 for l in linhas), 'linha larga demais: quebre com |'
img.save(saida); print('ok', saida)
