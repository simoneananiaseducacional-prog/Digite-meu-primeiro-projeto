"""Junta clipes verticais (ex.: cenas do CapCut), apaga a marca d'água do canto, escurece o topo
e coloca rótulo, texto e assinatura no estilo da página.

Uso: python3 cenas_com_texto.py roteiro.json saida.mp4 capa.png

roteiro.json: lista de cenas
  {"clipe": caminho, "rotulo": "1. SABEDORIA" (opcional),
   "linhas": [[texto, "normal"|"destaque"], ...],
   "depois": {"t": segundos, "linhas": [...]} (opcional: troca o texto no meio da cena)}
O texto da primeira cena aparece inteiro no quadro zero.
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import estilo, midia
from porta_de_entrada import camada_texto, assinatura, OURO

W, H, FPS = estilo.LARGURA, estilo.ALTURA, estilo.FPS
MARCA = (15, 15, 280, 100)  # canto superior esquerdo, onde o CapCut põe a marca
y = np.arange(H, dtype=np.float32)[:, None, None]
ESCURO = 1 - 0.72 * np.clip(1 - (y - 250) / 800, 0, 1)


def sem_marca(im):
    reg = im.crop((MARCA[0] - 40, MARCA[1], MARCA[2] + 60, MARCA[3] + 40)).filter(ImageFilter.GaussianBlur(25))
    im.paste(reg.crop((40, 0, 40 + MARCA[2] - MARCA[0], MARCA[3] - MARCA[1])), MARCA[:2])
    return im


def rotulo(txt, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if txt and a > 0:
        estilo.texto_espacado(ImageDraw.Draw(lay), (W / 2, 235), txt, estilo.sem_serifa(30, 600), OURO + (int(255 * a),), 6)
    return lay


def main():
    roteiro = json.load(open(sys.argv[1]))
    saida, capa = sys.argv[2], sys.argv[3]
    assin = assinatura()
    mudo = saida.replace('.mp4', '_mudo.mp4')
    g = midia.gravador(mudo, estatico=False)
    n = 0
    for k, cena in enumerate(roteiro):
        dur = midia.duracao(cena['clipe'])
        p = midia.leitor(cena['clipe'])
        tam = W * H * 3
        f = 0
        while True:
            buf = p.stdout.read(tam)
            if len(buf) < tam:
                break
            t = f / FPS
            im = sem_marca(Image.frombuffer('RGB', (W, H), buf))
            arr = np.asarray(im, dtype=np.float32) * ESCURO
            im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert('RGBA')
            linhas, t0 = cena['linhas'], 0.0
            if 'depois' in cena and t >= cena['depois']['t']:
                linhas, t0 = cena['depois']['linhas'], cena['depois']['t']
            alfas = []
            for i in range(len(linhas)):
                if k == 0 and t0 == 0:
                    alfas.append(1.0)
                else:
                    alfas.append(estilo.suavizar((t - t0 - 0.15 - 0.5 * i) / 0.4))
            if t0 and t - t0 < 0.4:  # some o texto anterior rápido
                pass
            im = Image.alpha_composite(im, rotulo(cena.get('rotulo'), 1.0 if k == 0 else estilo.suavizar(t / 0.3)))
            im = Image.alpha_composite(im, camada_texto(linhas, alfas))
            fade = min(1.0, (dur - t) / 0.3) if k < len(roteiro) - 1 else 1.0
            quadro = Image.alpha_composite(im, assin).convert('RGB')
            arr = np.asarray(quadro, dtype=np.float32) * max(fade, 0.0) if fade < 1 else np.asarray(quadro, dtype=np.float32)
            if n == 0:
                quadro.save(capa)
            g.stdin.write(estilo.para_bytes(arr))
            f += 1; n += 1
        p.wait()
    g.stdin.close(); g.wait()
    midia.juntar_audio(mudo, saida)
    print('ok', n / FPS)


if __name__ == '__main__':
    main()
