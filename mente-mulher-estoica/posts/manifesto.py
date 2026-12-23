"""Post 1080x1350 "Manifesto": foto real séria da Simone em preto e branco à direita (sem IA), abertura provocativa,
lista de valores, frase de domínio de si e Sêneca (Cartas a Lucílio, 113). Texto da própria Simone.
`desenhar(foto, n, fecho)` desenha só os n primeiros itens, para o reel reaproveitar.
Uso: python3 manifesto.py foto.jpg saida.jpg   # a foto nunca vai para o repositório
     python3 manifesto.py --sem-foto saida.jpg   # versão só texto
"""
import sys
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
from pathlib import Path

W, H = 1080, 1350
FUNDO, BR, CZ, G = (12, 11, 10), (238, 234, 226), (150, 145, 138), estilo.DOURADO
FT = Path('/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)

ABERTURA = 'Não venha até mim em busca de conselhos que alimentem seu ego.'
ITENS = ['Defendo a justiça, não a vingança.',
         'Prefiro a prosperidade,\nmas não dependo dela para ser feliz.',
         'Valorizo o conhecimento acima das aparências.',
         'Não confundo coragem com agressividade.',
         'Não confundo bondade com submissão.',
         'Não entrego minhas decisões aos meus impulsos.',
         'Não vivo em busca da aprovação alheia.',
         'Não sacrifico meu caráter\nem resposta ao caráter dos outros.']   # \n: quebra equilibrada
FECHO = 'O domínio que busco não é sobre os outros,\nmas sobre mim mesma.'
CITACAO, FONTE = '“Governar a si mesmo é o maior dos impérios.”', 'Sêneca, Cartas a Lucílio, 113'

def preparar_foto(foto, pw, ph, recorte):
    """Recorta (sem o coração e os pontinhos do story), limpa os pontinhos brancos e passa para preto e branco."""
    f = foto.crop(recorte).filter(ImageFilter.MedianFilter(3))
    f = ImageOps.grayscale(f); f = ImageEnhance.Contrast(f).enhance(1.12)
    return f.resize((pw, int(pw * f.height / f.width)), Image.LANCZOS).convert('RGB')   # mantém a proporção

def desenhar(foto, n=len(ITENS), fecho=True, w=W, h=H, recorte=(110, 70, 738, 1232), px=470, topo=110):
    img = Image.new('RGB', (w, h), FUNDO)
    pw = w - px
    ft_ = preparar_foto(foto, pw, h, recorte); img.paste(ft_, (px, 0)); fh = min(ft_.height, h)
    xs, ys = np.meshgrid(np.arange(w), np.arange(h))
    lat = np.where(xs < px, 1.0, np.clip(1 - (xs - px) / 240, 0, 1) ** 1.5)
    base = np.clip((ys - (fh - 230)) / 220, 0, 1) ** 1.1          # a foto some no preto antes da frase final
    som = Image.fromarray((np.maximum(lat, base) * 255).astype(np.uint8))
    img = Image.composite(Image.new('RGB', (w, h), FUNDO), img, som)
    d = ImageDraw.Draw(img); X, LARG = 70, 450
    y = topo
    fa = ebg('Medium', 44)
    for l in estilo.quebrar_linhas(ABERTURA, fa, LARG + 20):
        d.text((X, y), l, font=fa, fill=G, anchor='ls'); y += 52
    d.line([(X, y - 18), (X + 120, y - 18)], fill=G, width=2)
    y += 40
    fi = ebg('Regular', 30)
    for k, item in enumerate(ITENS[:n]):
        d.ellipse((X + 1, y - 17, X + 11, y - 7), fill=G)
        for l in estilo.quebrar_linhas(item, fi, LARG - 26):
            d.text((X + 26, y), l, font=fi, fill=BR, anchor='ls'); y += 36
        y += 14
    if fecho:
        y = max(y + 18, h - 245)
        ff = ebg('Italic', 34)
        for l in estilo.quebrar_linhas(FECHO, ff, w - 2 * X):
            d.text((X, y), l, font=ff, fill=BR, anchor='ls'); y += 42
        d.line([(X, y - 10), (w - X, y - 10)], fill=G, width=2)
        y += 40
        d.text((X, y), CITACAO, font=ebg('Italic', 38), fill=G, anchor='ls')
        d.text((X, y + 40), f'{FONTE}   ·   @mente_mulher_estoica', font=ebg('Regular', 24), fill=CZ, anchor='ls')
        assert y + 40 < h - 30, y
    return img

def desenhar_texto(n=len(ITENS), fecho=True, w=W, h=H, topo=160, fim=None, fundo=None):
    """Versão só texto, largura toda e letra maior (escolha da Simone: com foto ficava difícil de ler)."""
    img = fundo.copy() if fundo is not None else Image.new('RGB', (w, h), FUNDO)   # fundo: foto escurecida no reel
    d = ImageDraw.Draw(img); X = 100; LARG = w - 2 * X
    y = topo
    fa = ebg('Medium', 52)
    for l in estilo.quebrar_linhas(ABERTURA, fa, LARG):
        d.text((X, y), l, font=fa, fill=G, anchor='ls'); y += 62
    d.line([(X, y - 20), (X + 140, y - 20)], fill=G, width=2)
    y += 46
    fi = ebg('Regular', 40)
    for item in ITENS[:n]:
        d.ellipse((X + 1, y - 22, X + 13, y - 10), fill=G)
        for l in estilo.quebrar_linhas(item, fi, LARG - 34):
            d.text((X + 34, y), l, font=fi, fill=BR, anchor='ls'); y += 48
        y += 28
    if fecho:
        y = max(y + 30, (fim or h) - 250)   # fim: onde o bloco final termina (no reel, acima da legenda do app)
        ff = ebg('Italic', 38)
        for l in estilo.quebrar_linhas(FECHO, ff, LARG):
            d.text((X, y), l, font=ff, fill=BR, anchor='ls'); y += 46
        d.line([(X, y - 8), (w - X, y - 8)], fill=G, width=2)
        y += 46
        d.text((X, y), CITACAO, font=ebg('Italic', 42), fill=G, anchor='ls')
        d.text((X, y + 44), f'{FONTE}   ·   @mente_mulher_estoica', font=ebg('Regular', 26), fill=CZ, anchor='ls')
        assert y + 44 < h - 30, y
    return img

if __name__ == '__main__':
    if sys.argv[1] == '--sem-foto':
        desenhar_texto().save(sys.argv[2], quality=95); print('ok', sys.argv[2]); sys.exit()
    img = desenhar(Image.open(sys.argv[1]).convert('RGB'))
    img.save(sys.argv[2], quality=95); print('ok', sys.argv[2])
