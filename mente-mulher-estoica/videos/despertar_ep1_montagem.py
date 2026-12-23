"""O Despertar da Consciência, ep 1 (Heidegger): montagem sobre um vídeo da Simone.
Texto dela, sem alterar. O vídeo pessoal nunca entra no repositório.
Uso: python3 despertar_ep1_montagem.py entrada.mov saida.mp4 [t1,t2...]  (com tempos gera PNGs de prévia)
"""
import subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 29.5
FT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes')
F_MED = lambda s: ImageFont.truetype(f'{FT}/EBGaramond-Medium.ttf', s)
F_ITA = lambda s: ImageFont.truetype(f'{FT}/EBGaramond-Italic.ttf', s)
BRANCO, OURO = (255, 255, 255), (232, 200, 130)

# (início, fim, linhas, itálico dourado?)
FRASES = [
    (0.0, 4.0, ['Você vive a sua vida', 'ou a que esperam de você?'], False),
    (4.0, 7.6, ['Ninguém escolhe', 'onde nasce.'], False),
    (7.6, 12.3, ['Até que aquilo que sempre', 'pareceu natural', 'começa a incomodar.'], False),
    (12.3, 19.5, ['Esse incômodo pode ser', 'um chamado para despertar.'], True),
    (19.5, DUR, ['Não se trata de fugir de tudo,', 'mas de assumir', 'a própria existência.'], True),
]
CREDITO = 'Inspirado em Heidegger, Ser e Tempo (1927)'
SERIE = 'O DESPERTAR DA CONSCIÊNCIA'


def alfa(t, a, b, f=0.35, primeiro=False):
    if t < a or t >= b:
        return 0.0
    ent = 1.0 if primeiro else min(1, (t - a) / f)
    return max(0.0, min(ent, (b - t) / f if b < DUR else 1.0))


def texto_sombra(base, xy, txt, fonte, cor, a, anchor='mm', esp=0):
    if a <= 0:
        return
    cam = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    d.text((xy[0] + 2, xy[1] + 3), txt, font=fonte, fill=(0, 0, 0, int(200 * a)), anchor=anchor)
    cam = cam.filter(ImageFilter.GaussianBlur(5))
    d = ImageDraw.Draw(cam)
    d.text(xy, txt, font=fonte, fill=cor + (int(255 * a),), anchor=anchor)
    base.alpha_composite(cam)


def caixa(base, box, a, r=36):
    cam = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(cam).rounded_rectangle(box, r, fill=(18, 16, 15, int(150 * a)))
    base.alpha_composite(cam.filter(ImageFilter.GaussianBlur(6)))


def gradiente():
    g = np.zeros((H, W, 4), np.uint8)
    y = np.arange(H)[:, None]
    top = np.clip(1 - y / 900, 0, 1) ** 1.4 * 150
    bot = np.clip((y - 1350) / 570, 0, 1) ** 1.5 * 150
    g[..., 3] = np.broadcast_to(np.maximum(top, bot), (H, W)).astype(np.uint8)
    return Image.fromarray(g, 'RGBA')


GRAD = gradiente()


def sobrepor(img, t):
    base = img.convert('RGBA')
    base.alpha_composite(GRAD)
    f_serie = F_MED(30)
    texto_sombra(base, (W // 2, 190), '  '.join(SERIE), f_serie, BRANCO, 0.9)
    texto_sombra(base, (W // 2, 238), 'Heidegger', F_ITA(34), OURO, 0.9)
    for i, (a, b, linhas, ita) in enumerate(FRASES):
        al = alfa(t, a, b, primeiro=(i == 0))
        if al <= 0:
            continue
        fonte = F_ITA(70) if ita else F_MED(66)
        cor = OURO if ita else BRANCO
        for l in linhas:
            assert fonte.getlength(l) <= W - 2 * 110, l
        y0 = 420 - (len(linhas) - 1) * 42
        wmax = max(fonte.getlength(l) for l in linhas)
        caixa(base, (W // 2 - 20 - wmax / 2 - 44, y0 - 62, W // 2 - 20 + wmax / 2 + 44,
                     y0 + (len(linhas) - 1) * 84 + 56), al)
        for k, l in enumerate(linhas):
            texto_sombra(base, (W // 2 - 20, y0 + k * 84), l, fonte, cor, al)
    af = alfa(t, 21.0, DUR + 1)
    if af > 0:
        wc = F_ITA(34).getlength(CREDITO)
        caixa(base, (W // 2 - 20 - wc / 2 - 30, 1440, W // 2 - 20 + wc / 2 + 30, 1500), af, 30)
        texto_sombra(base, (W // 2 - 20, 1470), CREDITO, F_ITA(34), BRANCO, af)
        cam = Image.new('RGBA', base.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(cam)
        fs = F_MED(30)
        s = '  '.join('MENTE MULHER ESTOICA')
        w = fs.getlength(s)
        d.rounded_rectangle((W // 2 - 20 - w / 2 - 34, 1520, W // 2 - 20 + w / 2 + 34, 1582), 31,
                            fill=(0, 0, 0, int(230 * af)))
        d.text((W // 2 - 20, 1551), s, font=fs, fill=(255, 255, 255, int(255 * af)), anchor='mm')
        base.alpha_composite(cam)
    return base.convert('RGB')


def quadros(entrada):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', entrada, '-t', str(DUR), '-vf',
                          f'scale={W}:{H}:flags=lanczos,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    n = 0
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        yield n / FPS, Image.frombuffer('RGB', (W, H), buf)
        n += 1


def main():
    ent, sai = sys.argv[1], sys.argv[2]
    if len(sys.argv) > 3:
        alvo = [float(x) for x in sys.argv[3].split(',')]
        for t, im in quadros(ent):
            for a in alvo:
                if abs(t - a) < 0.5 / FPS:
                    sobrepor(im, t).save(sai.replace('.mp4', f'_{a:04.1f}.png'))
        return
    out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18',
                            '-movflags', '+faststart', sai], stdin=subprocess.PIPE)
    for t, im in quadros(ent):
        out.stdin.write(sobrepor(im, t).tobytes())
    out.stdin.close()
    out.wait()
    print('ok', sai)


if __name__ == '__main__':
    main()
