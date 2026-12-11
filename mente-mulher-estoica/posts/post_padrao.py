"""POST PADRÃO da página (feed 4:5), aprovado pela Simone em 09/12/2026.
Foto em círculo com aro dourado, traço vertical, nome em serifa e @; caixa com borda dourada fina,
frase em serifa creme, traço dourado curto e a fonte em itálico.
Usar SEMPRE este modelo quando ela pedir "post padrão" (não é o card_tweet).

    python3 post_padrao.py foto_perfil.jpg frase.json saida.jpg [--story]   # a foto nunca vai para o repositório
    Reels 9:16: post_padrao_reel.py
frase.json: {"paragrafos": [["linha", ...], ...], "fonte": ["linha 1", "linha 2"]}
"""
import sys, json
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
def ebg(n, t): return ImageFont.truetype(str(estilo.FONTES / f'EBGaramond-{n}.ttf'), t)
W, H = 1080, 1350
FUNDO, CREME, CZ, G = (12, 12, 12), (236, 230, 218), (150, 146, 140), estilo.DOURADO

def card(foto, c, n_par=None, fonte=True):
    """Desenha o card 4:5. n_par: quantos parágrafos mostrar (o espaço dos outros fica reservado); fonte: mostra a fonte."""
    im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
    # cabeçalho: foto em círculo com aro dourado
    D, cx, cy = 270, 230, 200
    f = Image.open(foto).convert('RGB'); fw, fh = f.size; s = min(fw, fh)
    f = f.crop(((fw - s) // 2, 0, (fw + s) // 2, s)).resize((D, D), Image.LANCZOS)
    m = Image.new('L', (D * 4, D * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), 255); m = m.resize((D, D), Image.LANCZOS)
    im.paste(f, (cx - D // 2, cy - D // 2), m)
    d.ellipse((cx - D // 2 - 4, cy - D // 2 - 4, cx + D // 2 + 4, cy + D // 2 + 4), outline=G, width=3)
    d.line((420, cy - 90, 420, cy + 90), fill=G, width=2)
    d.text((465, cy - 18), 'Mente Mulher Estoica', font=ebg('Medium', 62), fill=CREME, anchor='ls')
    d.text((465, cy + 52), '@mente_mulher_estoica', font=ebg('Regular', 36), fill=CZ, anchor='ls')
    # caixa com borda dourada
    bx0, by0, bx1, by1 = 58, 410, W - 58, H - 70
    d.rounded_rectangle((bx0, by0, bx1, by1), radius=34, outline=G, width=2)
    fc, X, LH = ebg('Regular', 62), 135, 92
    alt = sum(len(p) * LH for p in c['paragrafos']) + 40 * (len(c['paragrafos']) - 1) + 90 + len(c['fonte']) * 58
    y = by0 + max(80, (by1 - by0 - alt) // 2)
    for k, p in enumerate(c['paragrafos']):
        for l in p:
            assert d.textlength(l, font=fc) < bx1 - X - 60, l
            if n_par is None or k < n_par: d.text((X, y), l, font=fc, fill=CREME)
            y += LH
        y += 40
    y += 10
    if fonte: d.line((X, y, X + 180, y), fill=G, width=2)
    y += 50
    for l in c['fonte']:
        if fonte: d.text((X, y), l, font=ebg('Italic', 40), fill=CZ)
        y += 58
    assert y < by1 - 30, y
    return im

def vertical(img):
    """Card 4:5 centralizado num quadro 9:16 (Story e Reels)."""
    v = Image.new('RGB', (W, 1920), FUNDO); v.paste(img, (0, (1920 - H) // 2)); return v

if __name__ == '__main__':
    foto, c, saida = sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3]
    im = card(foto, c)
    if '--story' in sys.argv: im = vertical(im)
    im.save(saida, quality=95); print('ok', saida)
