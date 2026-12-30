"""Vídeo da Simone dirigindo à noite + áudio de referência (crédito @barretoimoveis_rj) com o texto aparecendo frase por frase.
Fonte EB Garamond, branco com destaque dourado em itálico, sombra, @ discreto. Ponte estoica na legenda: Marco Aurélio, Meditações 5.20.
Uso: python3 dirigir_letra.py video_simone.mov audio_referencia.mp4 saida.mp4
"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H, FPS = 1080, 1920, 30
VID, AUD, SAI = sys.argv[1], sys.argv[2], Path(sys.argv[3])
T = 53.8
FT = Path(__file__).with_name('fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
B, G = (245, 242, 235), estilo.DOURADO
# (início, fim, linhas [(texto, dourado?)]) cronometrado pelo áudio de referência
LETRA = [
    (0.2, 3.0, [('Há uma força silenciosa', 0), ('dentro de você,', 1)]),
    (3.4, 5.9, [('resistindo,', 1)]),
    (6.0, 8.8, [('recomeçando,', 1)]),
    (9.0, 13.0, [('acreditando mesmo quando', 0), ('tudo parece dizer o contrário.', 0)]),
    (13.6, 16.0, [('Nunca subestime', 0), ('o poder de continuar,', 1)]),
    (16.0, 18.8, [('mesmo machucada,', 0), ('mesmo cansada,', 0)]),
    (19.0, 25.6, [('porque é justamente', 0), ('nos dias mais difíceis', 0)]),
    (25.8, 29.9, [('que nascem os mais lindos', 0), ('testemunhos.', 1)]),
    (30.0, 34.6, [('Você não veio até aqui', 0), ('por acaso:', 1)]),
    (34.8, 39.9, [('há propósito até nas dores', 0), ('e luz até nos caminhos', 0), ('mais escuros.', 1)]),
    (40.0, 48.8, [('Você veio para', 0), ('vencer!', 1)]),
    (49.0, T, [('ACREDITE...', 1)]),
]
def cl(p): return max(0.0, min(1.0, p))
def camada(t):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for t0, t1, linhas in LETRA:
        a = cl((t - t0) / 0.5) * cl((t1 - t) / 0.5)
        if a <= 0: continue
        txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
        tam = 78 if len(linhas) < 3 else 70
        y = 520 - (len(linhas) - 1) * tam * 0.65
        for s, dour in linhas:
            f = ebg('Italic' if dour else 'Regular', tam + (8 if dour else 0))
            if s == 'ACREDITE...': f = ebg('Medium', 96)
            d.text((W / 2, y), s, font=f, fill=(G if dour else B) + (255,), anchor='ms'); y += tam * 1.3
        sombra = txt.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, int(v * 1.3)))
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.putalpha(sombra)
        bloco = Image.alpha_composite(sh, txt)
        bloco.putalpha(bloco.split()[3].point(lambda v: int(v * a)))
        lay = Image.alpha_composite(lay, bloco)
    estilo.texto_espacado(ImageDraw.Draw(lay), (W / 2, 1520), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(26, 500), (215, 210, 200, 200), 6)
    return lay
leitor = midia.leitor(VID, ate=T)
mudo = SAI.with_suffix('.mudo.mp4'); ff = midia.gravador(mudo, estatico=False)
n = int(T * FPS)
for i in range(n):
    raw = leitor.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    fr = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(H, W, 3)).convert('RGBA')
    fr = Image.alpha_composite(fr, camada(i / FPS)).convert('RGB')
    ff.stdin.write(estilo.para_bytes(np.asarray(fr, np.float32) * cl((T - i / FPS) / 0.6)))
ff.stdin.close(); ff.wait(); leitor.stdout.close()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(mudo), '-t', str(T), '-i', AUD, '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={T-1.2}:d=1.2', '-shortest',
                '-movflags', '+faststart', str(SAI)], check=True)
mudo.unlink(); print('ok', SAI)
