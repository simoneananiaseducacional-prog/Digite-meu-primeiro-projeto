"""Reel 9:16 "Estoicismo em 5 práticas": versão vertical do post (posts/pilares_estoicismo.py), com a foto real à direita
em altura total, título visível no quadro zero, zoom lento desde o início, pilares entrando um por um e a frase de
Epicteto (Manual, 5) no fim, com tempo de leitura. Texto e fontes vêm do post.
Uso: python3 pilares_reel.py foto.jpg saida.mp4 [capa.png]   # a foto nunca vai para o repositório
"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/posts')
import estilo, midia
from pilares_estoicismo import PILARES, FUNDO, BR, CZ, G, ebg
from PIL import Image, ImageDraw
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 16.0
ENTRADAS = [0.2, 2.0, 3.8, 5.6, 7.4, 9.2, 10.8]   # pilares 1 a 5, a frase final e a chamada para o desafio
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)

def fundo_com_foto(foto):
    PX, PW = 440, 640
    x0 = 330; x1 = x0 + int(foto.height * PW / H)        # recorte com a proporção do painel: rosto, celular e vestido
    rec = foto.crop((x0, 0, x1, foto.height)).resize((PW, H), Image.LANCZOS)
    img = Image.new('RGB', (W, H), FUNDO); img.paste(rec, (PX, 0))
    xs, ys = np.meshgrid(np.arange(W), np.arange(H))
    lat = np.where(xs < PX, 1.0, np.clip(1 - (xs - PX) / 300, 0, 1) ** 1.5)
    base = np.clip((ys - 1330) / 160, 0, 1) ** 1.2 * 0.95
    som = Image.fromarray((np.maximum(lat, base) * 255).astype(np.uint8))
    return Image.composite(Image.new('RGB', (W, H), FUNDO), img, som)

def desenhar(fundo, n, fecho, chamada=False):
    img = fundo.copy(); d = ImageDraw.Draw(img); X = 64
    d.text((X, 340), 'Estoicismo', font=ebg('Medium', 104), fill=G, anchor='ls')
    d.text((X, 400), 'em 5 práticas para a vida real', font=ebg('Italic', 44), fill=BR, anchor='ls')
    d.line([(X, 438), (X + 480, 438)], fill=G, width=2)
    y = 520
    for k, (tit, corpo, fonte) in enumerate(PILARES, 1):
        if k > n: break
        d.text((X, y + 10), str(k), font=ebg('Regular', 86), fill=G, anchor='ls')
        tx = X + 66
        d.text((tx, y - 24), tit, font=estilo.sem_serifa(30, 600), fill=BR, anchor='ls')
        yy = y + 16
        for l in estilo.quebrar_linhas('\n'.join(corpo), ebg('Regular', 31), 510):   # coluna escura, sem invadir a foto
            d.text((tx, yy), l, font=ebg('Regular', 31), fill=BR, anchor='ls'); yy += 36
        d.text((tx, yy + 2), fonte, font=ebg('Italic', 24), fill=CZ, anchor='ls')
        y = yy + 94
        if k < 5: d.line([(X, y - 60), (X + 500, y - 60)], fill=(60, 56, 50), width=1)
    if fecho:
        yf = max(y + 10, 1480)
        d.line([(X, yf - 56), (W - X, yf - 56)], fill=G, width=2)
        d.text((W / 2, yf), '“Não são as coisas que nos perturbam,', font=ebg('Italic', 44), fill=BR, anchor='ms')
        d.text((W / 2, yf + 54), 'mas os julgamentos que fazemos sobre elas.”', font=ebg('Italic', 44), fill=G, anchor='ms')
        d.text((W / 2, yf + 98), 'Epicteto, Manual, 5   ·   @mente_mulher_estoica', font=ebg('Regular', 26), fill=CZ, anchor='ms')
    if chamada:   # chamada discreta para o Desafio Estoico (link na bio), com seta para a legenda
        yc = 1645
        d.text((W / 2, yc), 'Faça o Desafio Estoico  ·  link na bio', font=estilo.sem_serifa(28, 500), fill=G, anchor='ms')
        ax, ay = W / 2, yc + 22
        d.line([(ax, ay), (ax, ay + 34)], fill=G, width=3)
        d.line([(ax - 11, ay + 23), (ax, ay + 35), (ax + 11, ay + 23)], fill=G, width=3, joint='curve')
    return img

if __name__ == '__main__':
    foto = Image.open(sys.argv[1]).convert('RGB'); fundo = fundo_com_foto(foto)
    etapas = [np.asarray(desenhar(fundo, n, False), np.float32) for n in range(6)] + [np.asarray(desenhar(fundo, 5, True), np.float32), np.asarray(desenhar(fundo, 5, True, True), np.float32)]
    def quadro(t):
        k = sum(1 for e in ENTRADAS if t >= e)
        post = etapas[k]
        if k >= 1:
            p = sv((t - ENTRADAS[k - 1]) / 0.6); post = etapas[k - 1] * (1 - p) + etapas[k] * p
        z = 1 + 0.04 * t / T                          # zoom lento: movimento desde o quadro zero
        im = Image.fromarray(post.astype(np.uint8)); zw, zh = int(W * z), int(H * z)
        return im.resize((zw, zh), Image.BICUBIC).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    saida = Path(sys.argv[2])
    if len(sys.argv) > 3: quadro(T - 1).save(sys.argv[3])
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for i in range(int(T * FPS)):
        t = i / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
