"""Reel Beth & Rip (Yellowstone): cura mútua x o que depende de nós (Epicteto, Manual, 1).
Refeito do zero com as 3 imagens limpas da Simone (campo, abraço, sofá), sem logo nem etiqueta.
Mesmos textos e tempos do vídeo original (49 s, para dar tempo de ler), com:
- quadro zero com a foto em tela cheia, movimento e gancho em "você";
- nada de tela preta: as telas de texto ficam sobre a foto escurecida;
- pergunta no fim.
As imagens ficam fora do repositório.
Uso: python3 beth_rip.py campo.png abraco.png sofa.png saida.mp4 capa.png [audio_original.mp4] [t1,t2 prévia]
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from pathlib import Path
W, H, FPS, T = 1080, 1920, 30, 49.0
FT = Path(__file__).with_name('fontes')
def ebg(nome, t): return ImageFont.truetype(str(FT / f'EBGaramond-{nome}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def ap(t, t0, d=0.4): return estilo.suavizar((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.4): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
DOURADO = estilo.DOURADO
BRANCO = (245, 240, 230)

a = sys.argv[1:]
fotos = [Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS) for p in a[:3]]
saida, capa = Path(a[3]), Path(a[4])
audio = Path(a[5]) if len(a) > 5 and a[5] else None
previa = a[6] if len(a) > 6 else None

# (início, fim, foto, brilho da foto, linhas [(texto, estilo)], posição do texto)
CENAS = [
    (0.0, 3.5, 0, 1.0, None, None),                                   # gancho (desenhado à parte)
    (3.5, 7.4, 0, 0.28, [('E se duas pessoas machucadas', 'r'), ('pudessem se reconstruir', 'r'), ('juntas?', 'd')], 'c'),
    (7.4, 10.4, 0, 0.28, [('Ela aprendeu cedo', 'r'), ('a se proteger.', 'd')], 'c'),
    (10.4, 13.5, 0, 0.28, [('Ele carrega', 'r'), ('as próprias dores.', 'd')], 'c'),
    (13.5, 17.4, 1, 1.0, [('Com ele,', 'r'), ('ela aprendeu a baixar a guarda.', 'd')], 'b'),
    (17.4, 20.9, 1, 0.28, [('Com ela,', 'r'), ('ele aprendeu a acolher.', 'd')], 'c'),
    (20.9, 24.9, 2, 1.0, [('Existe um nome para isso:', 'r'), ('cura mútua.', 'D')], 'b'),
    (24.9, 28.4, 2, 0.25, [('Ninguém salva ninguém.', 'r'), ('Cada um muda o que pode.', 'd')], 'c'),
    (28.4, 32.3, 2, 0.25, [('Epicteto separava', 'r'), ('o que depende de nós', 'd'), ('do que não depende.', 'r')], 'c'),
    (32.3, 35.4, 2, 0.25, [('Fora do seu alcance:', 'p'), ('a cura do outro.', 'd')], 'c'),
    (35.4, 38.7, 1, 0.25, [('Nas suas mãos:', 'p'), ('o modo como você', 'r'), ('trata quem ama.', 'd')], 'c'),
    (38.7, 42.2, 1, 0.25, [('E o que você faz', 'r'), ('com os próprios impulsos.', 'd')], 'c'),
    (42.2, 49.0, 0, 0.22, [('Você já viveu', 'r'), ('uma cura mútua?', 'D'), ('Me conta aqui.', 'p')], 'c'),
]
FONTES = {'r': (ebg('Regular', 70), BRANCO), 'd': (ebg('Italic', 76), DOURADO),
          'D': (ebg('Italic', 96), DOURADO), 'p': (ebg('Italic', 48), (215, 208, 195))}

def fundo(i, br, t, t0, t1):
    k = 1.03 + 0.07 * cl((t - t0) / (t1 - t0))
    f = fotos[i]; w, h = W / k, H / k
    im = f.crop(((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2)).resize((W, H), Image.BICUBIC)
    return ImageEnhance.Brightness(im).enhance(br)

def gradiente(im, y0, y1, forca=200):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for y in range(y0, y1):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(forca * cl((y - y0) / (0.45 * (y1 - y0))))))
    return Image.alpha_composite(im, lay)

def texto(im, linhas, pos, a, sobe=True):
    if a < 0.02: return im
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    alturas = [FONTES[e][0].size * 1.25 for _, e in linhas]
    tot = sum(alturas)
    y = (H / 2 - tot / 2) if pos == 'c' else (1520 - tot / 2)
    y += 18 * (1 - a)
    for (s, e), h in zip(linhas, alturas):
        f, cor = FONTES[e]
        d.text((W / 2, y + h / 2), s, font=f, fill=cor + (255,), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 160))
        y += h
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def quadro(t):
    cena = next(c for c in CENAS if c[0] <= t < c[1]) if t < T else CENAS[-1]
    t0, t1, i, br, linhas, pos = cena
    im = fundo(i, br, t, t0, t1).convert('RGBA')
    # emenda suave entre fotos diferentes
    idx = CENAS.index(cena)
    if idx > 0 and t - t0 < 0.35:
        p = CENAS[idx - 1]
        ant = fundo(p[2], p[3], t, p[0], p[1]).convert('RGBA')
        im = Image.blend(ant, im, (t - t0) / 0.35)
    if idx == 0:
        im = gradiente(im, 1150, H, 215)
        d = ImageDraw.Draw(im)
        d.text((W / 2, 175), 'Beth & Rip  ·  Yellowstone', font=ebg('Italic', 46), fill=(240, 235, 225, 255),
               anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 180))
        im = texto(im, [('Você já amou alguém', 'r'), ('que também carregava', 'r'), ('feridas?', 'D')], 'b', 1.0)
    else:
        if pos == 'b': im = gradiente(im, 1150, H, 215)
        # primeira linha entra, o resto entra um pouco depois
        a1 = jan(t, t0 + 0.1, t1 + (0.4 if idx == len(CENAS) - 1 else 0))
        a2 = jan(t, t0 + 0.7, t1 + (0.4 if idx == len(CENAS) - 1 else 0))
        im = texto(im, [(s, e) if k == 0 else (' ', e) for k, (s, e) in enumerate(linhas)], pos, a1)
        im = texto(im, [(' ', e) if k == 0 else (s, e) for k, (s, e) in enumerate(linhas)], pos, a2)
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1800), '@MENTE_MULHER_ESTOICA',
                          estilo.sem_serifa(26, 500), (235, 230, 220, 200), 6)
    return im.convert('RGB')

quadro(1.2).save(capa)
if previa:
    for tt in [float(v) for v in previa.split(',')]: quadro(tt).save(saida.with_name(f'br_{tt:05.1f}.png'))
    sys.exit()
mudo = saida.with_suffix('.mudo.mp4')
ff = midia.gravador(mudo, estatico=False)
for k in range(int(T * FPS)):
    t = k / FPS
    ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.5)))
ff.stdin.close(); ff.wait()
if audio:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(mudo), '-i', str(audio), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={T - 1.5}:d=1.5',
                    str(saida)], check=True)
else:
    midia.juntar_audio(mudo, saida)
print('ok', saida)
