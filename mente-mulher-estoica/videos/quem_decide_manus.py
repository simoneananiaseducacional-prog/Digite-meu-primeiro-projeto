"""Reel "Quem decide pela mulher?" sobre o fundo de IA do Manus (sala de aula vazia, lenço vinho). Rótulo de IA LIGADO.
Roteiro de 9 telas aprovado em 30/11/2026, com a fonte no rodapé de cada tela, acima dos controles do Instagram.
Movimento no quadro zero: zoom lento e poeira dourada na luz da janela (aprendizado 038).
Fontes: ONU Mulheres (2025); UNAMA via AP (out. 2026); AFP (23/03/2022); HRW (2022); Anistia (2023);
Origins (OSU); TPI (jul. 2025); Musônio Rufo, Diatribe III. Pesquisa: pesquisas/2026-11-30-quem-decide-pela-mulher-taliba.md
Versão com burca (30/11): cenas do vídeo revisado do Manus, sem os textos antigos (removidos por inpainting).
Outros episódios: acrescentar --telas roteiro.json (ex.: frases/serie_afeg_ep2.json).
Uso: python3 quem_decide_manus.py fundo_limpo.png saida.mp4 [capa.png]
     python3 quem_decide_manus.py burca.png@0,lenco.png@7.5,mesa.png@16,burca.png@25.5,sala.png@35 saida.mp4 capa.png   # o fundo fica fora do repositório
"""
import sys, math, json, numpy as np
ARQ_TELAS = None
if '--telas' in sys.argv:                                    # roteiro em JSON (outros episódios da série)
    i = sys.argv.index('--telas'); ARQ_TELAS = sys.argv[i + 1]; del sys.argv[i:i + 2]
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 42.5
B, G, C = (245, 240, 232), estilo.DOURADO, (215, 208, 196)
FT = Path(__file__).with_name('fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)
def ap(t, t0, d=0.4): return sv((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.4): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
# fundo: uma imagem, ou cenas "img@t0,img@t0,..." (cada cena começa em t0, com fusão de 0,6 s)
CENAS = [(float(c.split('@')[1]) if '@' in c else 0.0, Image.open(c.split('@')[0]).convert('RGB').resize((W, H))) for c in sys.argv[1].split(',')]
saida = Path(sys.argv[2]); capa = Path(sys.argv[3]) if len(sys.argv) > 3 else None
R, I, S = ebg('Regular', 62), ebg('Italic', 66), ebg('Medium', 40)

def b(x, a=0): return (x, R, B, a)
def g(x, a=0): return (x, I, G, a)
TELAS = [
    (-1, 3.5, 400, [('Quem decide', ebg('Medium', 100), B, 0), ('pela mulher?', ebg('Italic', 108), G, 0)], None),
    (3.5, 7.5, 330, [b('Desde que o Talibã voltou'), b('ao poder no Afeganistão,'), b('em 2021,'),
                     g('meninas não podem cursar', 0.6), g('o ensino secundário.', 0.6)], 'ONU Mulheres, 2025'),
    (7.5, 12.5, 290, [b('E mulheres são presas'), b('pela roupa:'), g('pelo menos 52 mulheres', 0.6), g('e uma menina,', 0.6),
                      b('de julho a setembro de 2026,', 1.2), b('por cabelo à mostra, lenço', 1.2), b('colorido ou maquiagem.', 1.2)],
     'ONU (UNAMA), out. 2026'),
    (12.5, 16.0, 380, [g('Mas 92% dos afegãos'), b('entrevistados querem'), b('as meninas na escola.')], 'ONU Mulheres, ago. 2025'),
    (16.0, 22.0, 290, [b('Se tanta gente apoia,'), ('quem impede?', ebg('Italic', 84), G, 0), b('Em 23 de março de 2022,', 1.0),
                       b('o Talibã mandou fechar', 1.0), b('as escolas secundárias', 1.0), b('para meninas', 1.0),
                       g('horas depois de reabrirem.', 1.8)], 'AFP · 23 mar. 2022'),
    (22.0, 25.5, 360, [b('Mulheres que protestaram'), b('contra as restrições'), g('também foram detidas', 0.5), b('pelo Talibã.', 0.5)],
     'Human Rights Watch, 2022 · Anistia Internacional, 2023'),
    (25.5, 31.0, 300, [b('Não começou com o Talibã.'), b('Costumes antigos e mais de'), b('40 anos de guerra já'),
                       b('restringiam as mulheres.'), g('O Talibã transformou', 1.6), g('isso em lei.', 1.6)],
     'Origins (Ohio State University) · ONU, ago. 2024'),
    (31.0, 35.0, 340, [b('Para o Tribunal'), b('Penal Internacional, é'), g('crime contra a humanidade:', 0.5),
                       g('perseguição por gênero.', 0.5)], 'Tribunal Penal Internacional, jul. 2025'),
    (35.0, 39.0, 360, [b('Há quase 2 mil anos,'), g('o estoico Musônio Rufo', 0.3), b('já defendia que as mulheres', 0.6),
                       b('deveriam estudar filosofia.', 0.6)], 'Musônio Rufo, Diatribe III'),
    (39.0, T + 1, 400, [b('O que você aprendeu em casa'), g('e decidiu', 0.4), g('não repetir?', 0.4)], None),
]

if ARQ_TELAS:
    _j = json.load(open(ARQ_TELAS)); T = _j['T']
    _E = {'b': (R, B), 'g': (I, G), 'titulo': (ebg('Medium', 100), B), 'titulo_g': (ebg('Italic', 108), G), 'destaque': (ebg('Italic', 84), G)}
    TELAS = [(t['t0'], T + 1 if t['t1'] == 'fim' else t['t1'], t['y0'], [(x, *_E[e], a) for x, e, a in t['linhas']], t.get('fonte'))
             for t in _j['telas']]

def texto(im, xy, s, f, cor, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=f, fill=cor + (255,), anchor='ms')
    sh = lay.split()[3].filter(ImageFilter.GaussianBlur(14)); s2 = Image.new('RGBA', im.size, (0, 0, 0, 255)); s2.putalpha(sh.point(lambda v: min(255, v * 3)))
    lay = Image.alpha_composite(s2, lay); lay.putalpha(lay.split()[3].point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

rng = np.random.default_rng(7)
PO = [(rng.uniform(560, 1080), rng.uniform(0, 1400), rng.uniform(1.5, 4), rng.uniform(0, 6.28), rng.uniform(8, 22)) for _ in range(70)]

def cena(img, t, t0):
    z = 1.0 + 0.012 * (t - t0 + 1)                           # zoom lento: movimento desde o quadro zero
    cx, cy = W / 2, 1100; w, h = W / z, H / z; x0, y0 = cx - cx / z, cy - cy / z
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.LANCZOS)

def quadro(t):
    k = max(i for i, (t0, _) in enumerate(CENAS) if t >= t0 or i == 0)
    im = cena(CENAS[k][1], t, CENAS[k][0])
    if k > 0 and t < CENAS[k][0] + 0.6:                      # fusão com a cena anterior
        im = Image.blend(cena(CENAS[k - 1][1], t, CENAS[k - 1][0]), im, sv((t - CENAS[k][0]) / 0.6))
    im = im.convert('RGBA')
    # escurece o topo para a leitura
    veu = np.zeros((H, W, 4), np.uint8); veu[..., 3] = (np.clip(1 - np.arange(H) / 1250, 0, 1) ** 0.9 * 165).astype(np.uint8)[:, None]
    im = Image.alpha_composite(im, Image.fromarray(veu))
    po = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(po)
    for x, y, r, f, v in PO:
        yy = (y + v * t) % 1400 + 100; xx = x - 60 * math.sin(t * 0.3 + f) - (yy - 100) * 0.25
        a = int(150 * (0.5 + 0.5 * math.sin(t * 1.3 + f)))
        dp.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 225, 170, a))
    im = Image.alpha_composite(im, po.filter(ImageFilter.GaussianBlur(1.2)))
    for t0, t1, y0, linhas, fonte in TELAS:
        a = jan(t, t0, t1)
        if a < 0.02: continue
        y = y0
        for s, f, cor, atraso in linhas:
            im = texto(im, (W / 2, y), s, f, cor, a * (ap(t, t0 + atraso) if atraso else 1)); y += int(f.size * 1.25)
        if fonte: im = texto(im, (W / 2, 1500), fonte, S, C, a * ap(t, t0 + 0.6))
    return im.convert('RGB')

if __name__ == '__main__':
    for _, _, _, linhas, _ in TELAS:
        for s, f, *_ in linhas: assert f.getlength(s) < 960, s
    if capa: quadro(1.5).save(capa)
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for k in range(int(T * FPS)):
        t = k / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
