"""Reel "porta de entrada": sequência de imagens com zoom lento, texto no terço superior e assinatura.

Uso: python3 porta_de_entrada.py roteiro.json saida.mp4 capa.png

roteiro.json: lista de cenas {"imagem": caminho, "dur": segundos, "linhas": [[texto, "normal"|"destaque"], ...]}
O texto da primeira cena aparece inteiro no quadro zero (gancho legível desde o início).
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import estilo, midia

W, H, FPS = estilo.LARGURA, estilo.ALTURA, midia.FPS
CREME = (246, 238, 222)
OURO = (226, 192, 132)
F_NORMAL = estilo.playfair(68)
F_DESTAQUE = estilo.playfair(78, italica=True)
TRANS = 0.45  # crossfade entre cenas
Y_TEXTO = 330


def preparar(caminho):
    im = Image.open(caminho).convert('RGB')
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def com_zoom(im, p):
    z = 1.0 + 0.07 * p
    w, h = W / z, H / z
    x, y = (W - w) / 2, (H - h) / 2
    return im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))


def camada_texto(linhas, alfas):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    som = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(lay), ImageDraw.Draw(som)
    y = Y_TEXTO
    for (txt, tipo), a in zip(linhas, alfas):
        f = F_DESTAQUE if tipo == 'destaque' else F_NORMAL
        cor = OURO if tipo == 'destaque' else CREME
        for parte in estilo.quebrar_linhas(txt, f, W - 2 * estilo.MARGEM_X):
            if a > 0:
                ds.text((W / 2, y), parte, font=f, fill=(0, 0, 0, int(200 * a)), anchor='mm')
                d.text((W / 2, y), parte, font=f, fill=cor + (int(255 * a),), anchor='mm')
            y += int(f.size * 1.3)
        y += 10
    som = som.filter(ImageFilter.GaussianBlur(12))
    return Image.alpha_composite(som, lay)


def assinatura():
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    som = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    y, cx = 1700, W / 2
    ImageDraw.Draw(som).rounded_rectangle([cx - 300, y - 30, cx + 300, y + 30], 30, fill=(0, 0, 0, 150))
    d.line([(cx - 265, y), (cx - 195, y)], fill=OURO + (230,), width=2)
    d.line([(cx + 195, y), (cx + 265, y)], fill=OURO + (230,), width=2)
    estilo.texto_espacado(d, (cx, y), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 500), CREME + (245,), 4)
    return Image.alpha_composite(som.filter(ImageFilter.GaussianBlur(16)), lay)


def quadro_cena(cena, base, t):
    p = t / cena['dur']
    im = com_zoom(base, min(p, 1.0)).convert('RGBA')
    alfas = []
    for i, _ in enumerate(cena['linhas']):
        if cena.get('imediato'):
            alfas.append(1.0)
        else:
            inicio = 0.15 + 0.55 * i
            alfas.append(estilo.suavizar((t - inicio) / 0.45))
    return Image.alpha_composite(im, camada_texto(cena['linhas'], alfas))


def main():
    roteiro = json.load(open(sys.argv[1]))
    saida, capa = sys.argv[2], sys.argv[3]
    roteiro[0]['imediato'] = True
    bases = [preparar(c['imagem']) for c in roteiro]
    assin = assinatura()
    inicios, t0 = [], 0.0
    for c in roteiro:
        inicios.append(t0); t0 += c['dur']
    total = t0
    mudo = saida.replace('.mp4', '_mudo.mp4')
    g = midia.gravador(mudo, estatico=False)
    for n in range(int(total * FPS)):
        t = n / FPS
        i = max(k for k, s in enumerate(inicios) if s <= t)
        quadro = quadro_cena(roteiro[i], bases[i], t - inicios[i])
        fim = inicios[i] + roteiro[i]['dur']
        if i + 1 < len(roteiro) and t > fim - TRANS:
            prox = quadro_cena(roteiro[i + 1], bases[i + 1], 0.0)
            quadro = Image.blend(quadro, prox, (t - (fim - TRANS)) / TRANS)
        quadro = Image.alpha_composite(quadro, assin).convert('RGB')
        arr = estilo.granulado(np.asarray(quadro, dtype=np.float32), 3.0)
        if n == 0:
            Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(capa)
        g.stdin.write(estilo.para_bytes(arr))
    g.stdin.close(); g.wait()
    midia.juntar_audio(mudo, saida)
    print('ok', total)


if __name__ == '__main__':
    main()
