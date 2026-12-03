"""Post 1080x1350 "Estoicismo em 5 práticas para a vida real": foto real da Simone à direita (sem IA), texto editorial à esquerda,
números em serifa no lugar de ícones, dourado chapado, fonte em cada pilar e frase final original de Epicteto (Manual, 5).
Uso: python3 pilares_estoicismo.py foto.jpg saida.jpg   # a foto nunca vai para o repositório
"""
import sys
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np

W, H = 1080, 1350
FUNDO, BR, CZ, G = (12, 11, 10), (238, 234, 226), (150, 145, 138), estilo.DOURADO
FT = Path('/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)

PILARES = [
    ('Foco no que depende de você', ['Suas escolhas, suas atitudes, sua resposta.', 'O resto, você apoia, mas solta.'], 'Epicteto, Manual, 1'),
    ('Aceitação da realidade', ['Aceite o que já aconteceu.', 'Aceitar não é tolerar o desrespeito.'], 'Epicteto, Manual, 8'),
    ('Virtude como prioridade', ['Sabedoria, coragem, justiça e temperança.', 'Nada vale mais que isso.'], 'Marco Aurélio, Meditações, 3.6'),
    ('O obstáculo como treino', ['“O que está no caminho', 'se torna o caminho.”'], 'Marco Aurélio, Meditações, 5.20'),
    ('Memento mori', ['A vida é curta.', 'Não adie o essencial.'], 'Marco Aurélio, Meditações, 2.11'),
]

def desenhar(foto, n=5, fecho=True):
    """Desenha o post com os n primeiros pilares e, se fecho, a frase final."""
    img = Image.new('RGB', (W, H), FUNDO)
    # foto real à direita, recortada do rosto até o joelho, fundida ao preto pela esquerda e por baixo
    PX, PW = 540, 540
    rec = foto.crop((200, 0, 1240, 2600)).resize((PW, int(PW * 2600 / 1040)), Image.LANCZOS).crop((0, 0, PW, H))
    img.paste(rec, (PX, 0))
    xs, ys = np.meshgrid(np.arange(W), np.arange(H))
    lat = np.where(xs < PX, 1.0, np.clip(1 - (xs - PX) / 260, 0, 1) ** 1.6)           # degradê lateral
    base = np.clip((ys - 990) / 150, 0, 1) ** 1.2 * 0.94                        # degradê na base, para a frase final
    som = Image.fromarray((np.maximum(lat, base) * 255).astype(np.uint8))
    img = Image.composite(Image.new('RGB', (W, H), FUNDO), img, som)

    d = ImageDraw.Draw(img)
    X = 70
    d.text((X, 120), 'Estoicismo', font=ebg('Medium', 92), fill=G, anchor='ls')
    d.text((X, 172), 'em 5 práticas para a vida real', font=ebg('Italic', 40), fill=BR, anchor='ls')
    d.line([(X, 205), (X + 430, 205)], fill=G, width=2)
    y = 270
    for k, (tit, corpo, fonte) in enumerate(PILARES, 1):
        if k > n: break
        d.text((X, y + 8), str(k), font=ebg('Regular', 78), fill=G, anchor='ls')
        tx = X + 62
        d.text((tx, y - 22), tit, font=estilo.sem_serifa(27, 600), fill=BR, anchor='ls')
        yy = y + 14
        for l in corpo:
            d.text((tx, yy), l, font=ebg('Regular', 28), fill=BR, anchor='ls'); yy += 32
        d.text((tx, yy + 2), fonte, font=ebg('Italic', 22), fill=CZ, anchor='ls')
        y = yy + 96
        if k < 5: d.line([(X, y - 60), (X + 470, y - 60)], fill=(60, 56, 50), width=1)
    # frase final, largura toda
    yf = 1196
    if not fecho: return img
    d.line([(X, yf - 50), (W - X, yf - 50)], fill=G, width=2)
    d.text((W / 2, yf), '“Não são as coisas que nos perturbam,', font=ebg('Italic', 40), fill=BR, anchor='ms')
    d.text((W / 2, yf + 48), 'mas os julgamentos que fazemos sobre elas.”', font=ebg('Italic', 40), fill=G, anchor='ms')
    d.text((W / 2, yf + 88), 'Epicteto, Manual, 5   ·   @mente_mulher_estoica', font=ebg('Regular', 24), fill=CZ, anchor='ms')
    assert yf + 88 < H - 20, yf
    return img

if __name__ == '__main__':
    img = desenhar(Image.open(sys.argv[1]).convert('RGB'))
    img.save(sys.argv[2], quality=95); print('ok', sys.argv[2])
