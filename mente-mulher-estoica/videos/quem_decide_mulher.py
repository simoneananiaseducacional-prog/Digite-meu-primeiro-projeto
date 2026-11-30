"""Reel "Quem decide pela mulher?" (artigo da Simone, 30/11/2026). Vídeo simbólico desenhado, sem pessoas e sem IA:
sala de aula vazia, carteira com caderno, um lenço colorido levado pelo vento até a janela; depois o caderno se abre e brilha.
Dados conferidos: UNAMA via AP (52 mulheres e uma menina, jul-set/2026); ONU Mulheres (92%, ago/2025);
Platt e Polavieja (2016); Musônio Rufo, Diatribe III. Pesquisa: pesquisas/2026-11-30-quem-decide-pela-mulher-taliba.md
Uso: python3 quem_decide_mulher.py saida.mp4 [capa.png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 28.0
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
LENCO = (196, 92, 120)
FT = Path(__file__).with_name('fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)
def ap(t, t0, d=0.4): return sv((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.4): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None

CHAO, JX0, JY0, JX1, JY1 = 1500, 720, 760, 980, 1100   # chão e janela

def fundo_cena():
    im = Image.fromarray(np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)).convert('RGBA')
    luz = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(luz)
    dl.polygon([(JX0, JY0), (JX1, JY0), (560, CHAO), (180, CHAO)], fill=G + (38,))   # feixe de luz da janela
    im = Image.alpha_composite(im, luz.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(im, 'RGBA')
    d.line([(60, CHAO), (1020, CHAO)], fill=C + (200,), width=4)
    d.rectangle((JX0, JY0, JX1, JY1), outline=B + (230,), width=5, fill=(40, 36, 30, 255))
    d.line([((JX0 + JX1) / 2, JY0), ((JX0 + JX1) / 2, JY1)], fill=B + (200,), width=3)
    d.line([(JX0, (JY0 + JY1) / 2), (JX1, (JY0 + JY1) / 2)], fill=B + (200,), width=3)
    # carteira escolar
    d.rectangle((250, 1280, 560, 1300), fill=(90, 70, 45, 255), outline=G + (255,), width=3)
    for x in (270, 540):
        d.line([(x, 1300), (x, CHAO)], fill=G + (255,), width=5)
    d.rectangle((300, 1340, 520, 1352), outline=G + (200,), width=3)
    # cadeira
    d.line([(600, 1360), (700, 1360)], fill=G + (220,), width=5); d.line([(700, 1360), (700, 1230)], fill=G + (220,), width=5)
    for x in (610, 690):
        d.line([(x, 1360), (x, CHAO)], fill=G + (220,), width=5)
    return im

BASE = fundo_cena()

def lenco(d, t):
    """Lenço colorido: parado sobre a carteira, levado pelo vento até sair pela janela (0,8 s a 11 s)."""
    p = sv((t - 0.8) / 10.2)
    if p >= 1: return
    x = 420 + (JX1 + 160 - 420) * p
    y = 1268 - 260 * math.sin(math.pi * p * 0.9) - 120 * p
    a = 1 - ap(t, 10.0, 1.0)
    onda = [(x + k * 18, y + 14 * math.sin(t * 5 + k * 0.9) * min(1, p * 4 + 0.2)) for k in range(-5, 6)]
    alto = [(px, py - 34) for px, py in onda]
    d.polygon(onda + alto[::-1], fill=LENCO + (int(235 * a),))
    d.line(onda, fill=G + (int(200 * a),), width=2)

def caderno(d, t):
    ab = ap(t, 16.0, 1.2)
    cx, y = 410, 1278
    if ab < 0.02:
        d.rectangle((cx - 70, y - 14, cx + 70, y), fill=(230, 222, 205, 255), outline=G + (255,), width=2)
        return
    w = 70 + 40 * ab
    d.polygon([(cx, y), (cx - w, y - 10 - 20 * ab), (cx - w, y - 4), (cx, y + 4)], fill=(240, 232, 215, 255), outline=G + (255,))
    d.polygon([(cx, y), (cx + w, y - 10 - 20 * ab), (cx + w, y - 4), (cx, y + 4)], fill=(240, 232, 215, 255), outline=G + (255,))

def texto(im, xy, s, f, cor, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=f, fill=cor + (255,), anchor='ms')
    sh = lay.split()[3].filter(ImageFilter.GaussianBlur(8)); s2 = Image.new('RGBA', im.size, (0, 0, 0, 255)); s2.putalpha(sh)
    lay = Image.alpha_composite(s2, lay); lay.putalpha(lay.split()[3].point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

def bloco(im, t, t0, t1, linhas, y0=330):
    a = jan(t, t0, t1)
    y = y0
    for s, f, cor, atraso in linhas:
        im = texto(im, (W / 2, y), s, f, cor, a * (ap(t, t0 + atraso) if atraso else 1)); y += int(f.size * 1.25)
    return im

def quadro(t):
    im = BASE.copy(); d = ImageDraw.Draw(im, 'RGBA')
    brilho = ap(t, 16.4, 1.5)
    if brilho > 0.02:
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse((260, 1120, 560, 1360), fill=G + (int(90 * brilho),))
        im = Image.alpha_composite(im, gl.filter(ImageFilter.GaussianBlur(50))); d = ImageDraw.Draw(im, 'RGBA')
    caderno(d, t)
    lenco(d, t)
    R, I, M, S = ebg('Regular', 66), ebg('Italic', 70), ebg('Medium', 96), ebg('Regular', 34)
    im = bloco(im, t, -1, 3.6, [('Quem decide', M, B, 0), ('pela mulher?', ebg('Italic', 104), G, 0)], 380)
    im = bloco(im, t, 3.6, 8.4, [('No Afeganistão, entre julho', R, B, 0), ('e setembro de 2026,', R, B, 0),
                                  ('52 mulheres e uma menina', I, G, 0.6), ('foram presas ou detidas', I, G, 0.6),
                                  ('por cabelo à mostra, lenço', R, B, 1.4), ('colorido ou maquiagem.', R, B, 1.4),
                                  ('Missão da ONU no Afeganistão (UNAMA)', S, C, 1.4)], 250)
    im = bloco(im, t, 8.4, 12.6, [('Mas 92% dos afegãos', R, B, 0), ('dizem que as meninas', R, B, 0),
                                   ('devem continuar estudando.', I, G, 0.6), ('ONU Mulheres, 2025', S, C, 0.6)], 330)
    im = bloco(im, t, 12.6, 16.6, [('O machismo', M, B, 0), ('não está nos genes.', I, B, 0.4), ('Ele é ensinado.', ebg('Italic', 90), G, 1.2)], 340)
    im = bloco(im, t, 16.6, 20.8, [('E o exemplo', R, B, 0), ('ensina mais', I, G, 0.4), ('do que o discurso.', I, G, 0.4),
                                   ('Platt e Polavieja, 2016', S, C, 0.8)], 340)
    im = bloco(im, t, 20.8, 25.0, [('“As mulheres receberam', I, B, 0), ('a mesma razão', I, G, 0.3), ('que os homens.”', I, B, 0.3),
                                   ('Musônio Rufo, Diatribe III, século I', S, C, 0.6)], 340)
    im = bloco(im, t, 25.0, T + 1, [('O que você aprendeu em casa', R, B, 0), ('e decidiu', I, G, 0.4), ('não repetir?', I, G, 0.4)], 360)
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1720), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 500), (170, 165, 158, 210), 6)
    return im.convert('RGB')

if __name__ == '__main__':
    if capa: quadro(1.5).save(capa)
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for k in range(int(T * FPS)):
        t = k / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
