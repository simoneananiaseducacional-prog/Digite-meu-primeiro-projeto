"""Reel de trecho de música com letra em inglês e tradução logo abaixo, sobre cenas com zoom lento.

Uso: python3 letra_traduzida.py roteiro.json saida.mp4 capa.png

roteiro.json:
{"titulo": "MY LITTLE SPARROW",
 "cenas": [{"imagem": caminho, "dur": s, "recorte": [x0, y0, x1, y1] (opcional)}],
 "versos": [{"t": s, "ate": s, "en": "...", "pt": "..."}]   # "en" vazio = só a frase em português
}
Só o trecho que toca no reel entra na tela. A música é colocada no Instagram, no mesmo segundo do trecho.
O primeiro verso aparece inteiro no quadro zero.
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import estilo, midia
from porta_de_entrada import assinatura, OURO, CREME, com_zoom

W, H, FPS = estilo.LARGURA, estilo.ALTURA, estilo.FPS
TRANS = 0.5
F_EN = estilo.playfair(46, italica=True)
F_PT = estilo.playfair(70)
F_TIT = estilo.sem_serifa(28, 600)
Y_BLOCO = 1180  # centro do bloco de letra, acima da área da legenda do Instagram
y = np.arange(H, dtype=np.float32)[:, None, None]
ESCURO = (1 - 0.55 * np.clip((y - 850) / 500, 0, 1)) * (1 - 0.45 * np.clip(1 - (y - 120) / 300, 0, 1))


def preparar(cena):
    im = Image.open(cena['imagem']).convert('RGB')
    if 'recorte' in cena:
        im = im.crop(tuple(cena['recorte']))
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, yy = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, yy, x + W, yy + H))


def bloco(verso, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    som = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if a <= 0:
        return lay
    d, ds = ImageDraw.Draw(lay), ImageDraw.Draw(som)
    en = estilo.quebrar_linhas(verso['en'], F_EN, W - 2 * estilo.MARGEM_X) if verso['en'] else []
    pt = estilo.quebrar_linhas(verso['pt'], F_PT, W - 2 * estilo.MARGEM_X)
    alt = len(en) * 62 + (24 if en else 0) + len(pt) * 92
    yy = Y_BLOCO - alt / 2
    for parte, f, cor, passo in [(p, F_EN, CREME, 62) for p in en] + [(None, None, None, 24)] * bool(en) + [(p, F_PT, OURO, 92) for p in pt]:
        if parte:
            ds.text((W / 2, yy + passo / 2), parte, font=f, fill=(0, 0, 0, int(220 * a)), anchor='mm')
            d.text((W / 2, yy + passo / 2), parte, font=f, fill=cor + (int(255 * a),), anchor='mm')
        yy += passo
    return Image.alpha_composite(som.filter(ImageFilter.GaussianBlur(14)), lay)


def titulo(txt):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    estilo.texto_espacado(d, (W / 2, 250), txt, F_TIT, CREME + (230,), 8)
    d.line([(W / 2 - 40, 290), (W / 2 + 40, 290)], fill=OURO + (220,), width=2)
    return lay


def main():
    r = json.load(open(sys.argv[1]))
    saida, capa = sys.argv[2], sys.argv[3]
    cenas, versos = r['cenas'], r['versos']
    bases = [preparar(c) for c in cenas]
    inicios, t0 = [], 0.0
    for c in cenas:
        inicios.append(t0); t0 += c['dur']
    total = t0
    fixo = Image.alpha_composite(titulo(r['titulo']), assinatura())
    mudo = saida.replace('.mp4', '_mudo.mp4')
    g = midia.gravador(mudo, estatico=False)

    def quadro_imagem(i, t):
        im = com_zoom(bases[i], min(t / cenas[i]['dur'], 1.0))
        return np.asarray(im, dtype=np.float32) * ESCURO

    for n in range(int(total * FPS)):
        t = n / FPS
        i = max(k for k, s in enumerate(inicios) if s <= t)
        arr = quadro_imagem(i, t - inicios[i])
        fim = inicios[i] + cenas[i]['dur']
        if i + 1 < len(cenas) and t > fim - TRANS:
            p = (t - (fim - TRANS)) / TRANS
            arr = arr * (1 - p) + quadro_imagem(i + 1, 0.0) * p
        im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert('RGBA')
        for v in versos:
            if v['t'] <= t < v['ate']:
                a = 1.0 if v['t'] == 0 else estilo.suavizar((t - v['t']) / 0.35)
                a = min(a, estilo.suavizar((v['ate'] - t) / 0.3)) if v['ate'] < total else a
                im = Image.alpha_composite(im, bloco(v, a))
        quadro = Image.alpha_composite(im, fixo).convert('RGB')
        out = estilo.granulado(np.asarray(quadro, dtype=np.float32), 3.0)
        if n == 0:
            Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(capa)
        g.stdin.write(estilo.para_bytes(out))
    g.stdin.close(); g.wait()
    midia.juntar_audio(mudo, saida)
    print('ok', total)


if __name__ == '__main__':
    main()
