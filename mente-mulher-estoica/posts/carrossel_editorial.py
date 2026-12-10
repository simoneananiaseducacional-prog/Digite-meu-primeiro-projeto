"""Carrossel editorial (referências enviadas pela Simone em 10/12/2026):
foto P&B da própria Simone, tipografia mista (fino + negrito + itálico),
card estilo bloco de notas, linha em L e etiquetas no rodapé.

Uso: python3 carrossel_editorial.py capa.jpg retrato_pb.jpg pasta_saida
As fotos pessoais ficam fora do repositório (só caminhos por argumento).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1350
CANVAS = Path('/mnt/skills/examples/canvas-design/canvas-fonts')
CARVAO, CREME, TAUPE, CINZA = (38, 36, 34), (238, 233, 226), (140, 128, 116), (175, 168, 160)
TAGS = ['ESTOICISMO', 'INTELIGÊNCIA EMOCIONAL', 'DESENVOLVIMENTO HUMANO']


def F(nome, t):
    return ImageFont.truetype(str(CANVAS / nome), t)

FINO = lambda t: F('Italiana-Regular.ttf', t)
ITAL = lambda t: F('InstrumentSerif-Italic.ttf', t)
SERIF = lambda t: F('InstrumentSerif-Regular.ttf', t)
SANS = lambda t: F('Outfit-Regular.ttf', t)
NEGR = lambda t: F('Outfit-Bold.ttf', t)


def linha(d, x, y, partes, centro=False, esp=0):
    """partes = [(texto, fonte, cor)]; escreve tudo numa linha (baseline comum)."""
    larg = sum(d.textlength(t, font=f) for t, f, _ in partes) + esp * (len(partes) - 1)
    assert larg < W - 120, partes
    x0 = x - larg / 2 if centro else x
    for t, f, c in partes:
        d.text((x0, y), t, font=f, fill=c, anchor='ls')
        x0 += d.textlength(t, font=f) + esp
    return larg


def rodape(d, cor, k, n):
    f = SANS(22)
    xs = [W * 0.2, W * 0.5, W * 0.8]
    for x, t in zip(xs, TAGS):
        d.text((x, H - 60), t, font=f, fill=cor, anchor='ms')
    d.text((W - 60, 70), f'{k}/{n}', font=SANS(24), fill=cor, anchor='rs')
    d.text((60, 70), '@mente_mulher_estoica', font=SANS(24), fill=cor, anchor='ls')


def foto_fundo(caminho, escurece=0.55, desfoque=0, foco=(0.5, 0.35)):
    im = ImageOps.grayscale(Image.open(caminho)).convert('RGB')
    im = ImageOps.fit(im, (W, H), centering=foco)
    if desfoque:
        im = im.filter(ImageFilter.GaussianBlur(desfoque))
    grad = Image.new('L', (1, H))
    for y in range(H):
        grad.putpixel((0, y), int(255 * escurece * max(0, (y / H - 0.25) / 0.75) ** 0.9))
    preto = Image.new('RGB', (W, H), CARVAO)
    return Image.composite(preto, im, grad.resize((W, H)))


def card_notas(base, caixa, titulo, linhas, destaque=None):
    x0, y0, x1, y1 = caixa
    sombra = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x0 + 8, y0 + 14, x1 + 8, y1 + 14), 34, fill=(0, 0, 0, 90))
    base.paste(sombra.filter(ImageFilter.GaussianBlur(18)), (0, 0), sombra.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(caixa, 34, fill=(246, 243, 238))
    d.text((x0 + 50, y0 + 70), titulo, font=NEGR(22), fill=TAUPE, anchor='ls')
    d.text((x1 - 50, y0 + 70), '•••', font=NEGR(22), fill=TAUPE, anchor='rs')
    y = y0 + 160
    for t in linhas:
        if t == destaque:
            f = NEGR(50)
            wl = d.textlength(t, font=f)
            d.rectangle((x0 + 46, y - 48, x0 + 58 + wl, y + 14), fill=(222, 214, 204))
            d.line((x0 + 44, y - 56, x0 + 44, y + 20), fill=CARVAO, width=3)
        else:
            f = SANS(50)
        if t:
            d.text((x0 + 52, y), t, font=f, fill=CARVAO, anchor='ls')
        y += 70


def s_pilares(retrato):
    im = foto_fundo(retrato, escurece=0.92, foco=(0.5, 0.2)); d = ImageDraw.Draw(im)
    y = 900
    linha(d, 90, y, [('A empatia é um dos', SANS(52), CREME)])
    linha(d, 90, y + 105, [('cinco ', FINO(104), CREME), ('pilares', ITAL(112), CREME)])
    linha(d, 90, y + 175, [('da ', SANS(52), CREME), ('inteligência emocional', NEGR(52), CREME)])
    linha(d, 90, y + 245, [('segundo Daniel Goleman.', ITAL(46), CINZA)])
    return im


def s_dimensoes():
    im = Image.new('RGB', (W, H), CREME); d = ImageDraw.Draw(im)
    linha(d, 90, 230, [('Três ', FINO(96), CARVAO), ('dimensões', ITAL(100), CARVAO)])
    linha(d, 90, 300, [('da empatia', SANS(44), TAUPE)])
    itens = [('01', 'Cognitiva', ['compreender a perspectiva', 'e o estado emocional do outro.']),
             ('02', 'Emocional', ['ressoar com aquilo', 'que o outro vivencia.']),
             ('03', 'Solidária', ['mobilizar-se para contribuir,', 'quando possível.'])]
    y = 430
    for num, nome, desc in itens:
        d.line((90, y - 20, W - 90, y - 20), fill=CINZA, width=2)
        d.text((90, y + 75), num, font=FINO(90), fill=TAUPE, anchor='ls')
        d.text((250, y + 50), nome, font=NEGR(48), fill=CARVAO, anchor='ls')
        if nome == 'Solidária':
            d.text((250 + d.textlength(nome, font=NEGR(48)) + 16, y + 50), '(preocupação empática)',
                   font=ITAL(40), fill=TAUPE, anchor='ls')
        for i, t in enumerate(desc):
            d.text((250, y + 110 + i * 52), t, font=SANS(40), fill=CARVAO, anchor='ls')
        y += 270
    return im


def s_nasce():
    im = Image.new('RGB', (W, H), CARVAO); d = ImageDraw.Draw(im)
    linha(d, W / 2, 560, [('Dessa última', SANS(50), CINZA)], centro=True)
    linha(d, W / 2, 640, [('nasce o', ITAL(64), CINZA)], centro=True)
    linha(d, W / 2, 800, [('movimento', FINO(170), CREME)], centro=True)
    linha(d, W / 2, 920, [('solidário.', ITAL(150), CREME)], centro=True)
    return im


def s_nao(retrato):
    im = foto_fundo(retrato, escurece=0.5, desfoque=14, foco=(0.5, 0.3))
    card_notas(im, (110, 330, W - 110, 1000), 'NOTAS  ·  MOVIMENTO SOLIDÁRIO',
               ['Não por obrigação.', 'Não por pena.', 'Não por submissão.', '',
                'Mas porque todos temos', 'algo a oferecer.'], destaque='algo a oferecer.')
    return im


def s_estoicismo():
    im = Image.new('RGB', (W, H), CREME); d = ImageDraw.Draw(im)
    linha(d, 90, 330, [('O estoicismo', FINO(100), CARVAO)])
    linha(d, 90, 440, [('não termina no', NEGR(64), CARVAO)])
    linha(d, 90, 535, [('domínio ', SANS(64), CARVAO), ('de si.', ITAL(76), CARVAO)])
    d.line((300, 580, 300, 880), fill=CARVAO, width=3); d.line((300, 880, 470, 880), fill=CARVAO, width=3)
    linha(d, 500, 820, [('Serenidade não é', SANS(46), TAUPE)])
    linha(d, 500, 880, [('indiferença.', ITAL(60), CARVAO)])
    linha(d, 500, 980, [('Autonomia não é', SANS(46), TAUPE)])
    linha(d, 500, 1040, [('individualismo.', ITAL(60), CARVAO)])
    return im


def s_seneca():
    im = Image.new('RGB', (W, H), CARVAO); d = ImageDraw.Draw(im)
    d.text((W / 2, 470), '“', font=FINO(260), fill=TAUPE, anchor='ms')
    for i, t in enumerate(['Nenhum conhecimento,', 'por melhor que fosse,', 'lhe daria prazer', 'se fosse só para ele.']):
        linha(d, W / 2, 600 + i * 92, [(t, ITAL(76), CREME)], centro=True)
    d.line((W / 2 - 70, 1000, W / 2 + 70, 1000), fill=TAUPE, width=2)
    linha(d, W / 2, 1060, [('SÊNECA  ·  CARTAS A LUCÍLIO, 6.4', SANS(28), CINZA)], centro=True)
    return im


def s_redes(retrato):
    im = Image.new('RGB', (W, H), CREME); d = ImageDraw.Draw(im)
    foto = ImageOps.grayscale(Image.open(retrato)).convert('RGB')
    foto = ImageOps.fit(foto, (520, 640), centering=(0.45, 0.25))
    d.rectangle((90 + 18, 160 + 18, 90 + 520 + 18, 160 + 640 + 18), outline=TAUPE, width=2)
    im.paste(foto, (90, 160))
    linha(d, 650, 260, [('ENCONTREI', SANS(26), TAUPE)])
    linha(d, 650, 300, [('NAS REDES SOCIAIS', NEGR(26), TAUPE)])
    linha(d, 90, 930, [('uma maneira de exercer a', SANS(48), CARVAO)])
    linha(d, 90, 1040, [('empatia ', FINO(110), CARVAO), ('solidária.', ITAL(116), CARVAO)])
    linha(d, 90, 1130, [('Filosofia · estoicismo · inteligência emocional', SANS(32), TAUPE)])
    linha(d, 90, 1178, [('neurociência · psicanálise · desenvolvimento humano', SANS(32), TAUPE)])
    return im


def s_pergunta(retrato):
    im = foto_fundo(retrato, escurece=0.3, desfoque=16, foco=(0.5, 0.3))
    card_notas(im, (110, 420, W - 110, 900), 'NOTAS  ·  PARA VOCÊ',
               ['E você, já pensou', 'no que tem a oferecer?', '', 'Conte nos comentários.'],
               destaque='no que tem a oferecer?')
    return im


if __name__ == '__main__':
    capa, retrato, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    ims = [Image.open(capa).convert('RGB').resize((W, H)), s_pilares(retrato), s_dimensoes(), s_nasce(),
           s_nao(retrato), s_estoicismo(), s_seneca(), s_redes(retrato), s_pergunta(retrato)]
    escuros = {1, 3, 4, 6, 8}
    for k, im in enumerate(ims, 1):
        if k > 1:
            rodape(ImageDraw.Draw(im), CINZA if k - 1 in escuros else TAUPE, k, len(ims))
        im.save(out / f'{k:02d}.jpg', quality=95)
    w, h = 360, 450
    folha = Image.new('RGB', (w * 3, h * 3), 'white')
    for i, im in enumerate(ims):
        folha.paste(im.resize((w, h)), ((i % 3) * w, (i // 3) * h))
    folha.save(out / 'folha.jpg')
    print('ok', len(ims))
