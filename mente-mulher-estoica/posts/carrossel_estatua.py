"""Carrossel 4:5 da série "Estátuas reais" (registro 054).
Capa com a foto da estátua (licença livre, crédito obrigatório) sobre fundo nos tons do bronze;
demais lâminas só com texto, frases curtas e fonte exata.

    python3 carrossel_estatua.py roteiro.json pasta_saida [foto.jpg]
Sem foto, a capa sai só com tipografia (sem crédito de foto).
"""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
sys.path.insert(0, str(Path(__file__).parent.parent / 'videos'))
import estilo
W, H = 1080, 1350
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)

def fundo(c):
    im = Image.new('RGB', (W, H), tuple(c['fundo']))
    return im, ImageDraw.Draw(im)

def bloco(d, linhas, y, f, cor, centro=True):
    for l in linhas:
        assert d.textlength(l, font=f) < W - 160, l
        d.text((W // 2 if centro else 110, y), l, font=f, fill=cor, anchor='ma' if centro else 'la')
        y += int(f.size * 1.35)
    return y

def rodape(d, c, k, n):
    d.text((W // 2, H - 70), f"@mente_mulher_estoica   {k}/{n}", font=ebg('Regular', 30), fill=tuple(c['cinza']), anchor='ms')

def capa_texto(c):
    """Capa só com tipografia, quando não há foto livre disponível."""
    im, d = fundo(c)
    d.text((W // 2, 300), 'MARCO AURÉLIO', font=ebg('Medium', 44), fill=estilo.DOURADO, anchor='ma')
    d.line((W // 2 - 90, 380, W // 2 + 90, 380), fill=estilo.DOURADO, width=2)
    bloco(d, c['capa'], 520, ebg('Medium', 78), tuple(c['creme']))
    return im

def capa(c, foto):
    if not foto: return capa_texto(c)
    im, d = fundo(c)
    area = (90, 90, W - 90, 900)
    fi = Image.open(foto)
    if fi.mode == 'RGBA':   # estátua recortada: solta sobre o fundo, sem moldura
        fi.thumbnail((W - 140, 860), Image.LANCZOS)
        im.paste(fi, ((W - fi.width) // 2, 900 - fi.height), fi)
        bloco(d, c['capa_foto'], 950, ebg('Medium', 62), tuple(c['creme']))
        d.text((W // 2, H - 120), c['credito_foto'], font=ebg('Italic', 26), fill=tuple(c['cinza']), anchor='ms')
        return im
    if foto:
        f = ImageOps.fit(Image.open(foto).convert('RGB'), (area[2] - area[0], area[3] - area[1]), Image.LANCZOS, centering=(0.5, 0.35))
        im.paste(f, area[:2])
    else:
        d.rectangle(area, outline=tuple(c['cinza']), width=2)
        d.text(((area[0] + area[2]) // 2, (area[1] + area[3]) // 2), 'FOTO', font=ebg('Regular', 60), fill=tuple(c['cinza']), anchor='mm')
    d.rectangle(area, outline=estilo.DOURADO, width=2)
    y = bloco(d, c['capa'], 960, ebg('Medium', 66), tuple(c['creme']))
    d.text((W // 2, H - 120), c['credito_foto'], font=ebg('Italic', 26), fill=tuple(c['cinza']), anchor='ms')
    return im

def lamina(c, l):
    im, d = fundo(c)
    f = ebg('Italic' if l.get('citacao') else 'Regular', l.get('tam', 64))
    alt = len(l['texto']) * int(f.size * 1.35) + (110 if l.get('fonte') else 0)
    y = bloco(d, l['texto'], (H - alt) // 2 - 40, f, estilo.DOURADO if l.get('citacao') else tuple(c['creme']))
    if l.get('fonte'):
        y += 30; d.line((W // 2 - 90, y, W // 2 + 90, y), fill=estilo.DOURADO, width=2)
        d.text((W // 2, y + 40), l['fonte'], font=ebg('Italic', 38), fill=tuple(c['cinza']), anchor='ma')
    return im

if __name__ == '__main__':
    c = json.loads(Path(sys.argv[1]).read_text()); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    foto = sys.argv[3] if len(sys.argv) > 3 else None
    ims = [capa(c, foto)] + [lamina(c, l) for l in c['laminas']]
    for k, im in enumerate(ims, 1):
        rodape(ImageDraw.Draw(im), c, k, len(ims)); im.save(out / f'{k:02d}.jpg', quality=95)
    print('ok', len(ims), out)
