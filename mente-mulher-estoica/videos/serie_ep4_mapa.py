"""Série Amor & Limites, ep. 4: "Eu sei que me faz mal, mas eu sempre volto. Por quê?" (gancho escrito pela Simone).
Aprendizado 038/72 h: nada de título parado; quadro zero já com a cena (ela andando para a porta, mala na mão) e o gancho visível.
O celular acende ("volta pra mim"), um fio dourado a puxa de volta, o ciclo dor > alívio > promessa > volta se desenha em volta,
a rede de apoio chega, o fio se rompe e ela sai. Fecho com Epicteto, Manual 1. ~30 s, uma legenda explicando cada cena, termina na porta (emenda com o começo).
Base: Dutton e Painter (1993); Burke et al. (2001) e Landenburger (1989): sair é processo, o 1º passo é reconhecer.
Uso: python3 serie_ep4_mapa.py saida.mp4 [capa.png]
"""
import sys, math, numpy as np
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo, midia, personagens
from personagens import ela
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

W, H, FPS, T = 1080, 1920, 30, 30.0
B, G, C = estilo.BRANCO, estilo.DOURADO, estilo.CINZA
FT = Path(__file__).with_name('fontes')
def ebg(n, t): return ImageFont.truetype(str(FT / f'EBGaramond-{n}.ttf'), t)
def cl(p): return max(0.0, min(1.0, p))
def sv(p): p = cl(p); return p * p * (3 - 2 * p)
def ap(t, t0, d=0.35): return sv((t - t0) / d) if t > t0 else 0.0
def jan(t, t0, t1, d=0.35): return ap(t, t0, d) * (1 - ap(t, t1 - d, d))
saida = Path(sys.argv[1]); capa = Path(sys.argv[2]) if len(sys.argv) > 2 else None

CHAO, PORTA = 1420, 870
CEL = (190, 1180)
CX, CY, R = 540, 860, 200            # ciclo (coordenadas de tela)
K, CENTRO, TELA_Y = 1.17, (590, 1250), 1330   # câmera: aproxima a cena
T_NOTIF, T_VIRA, T_PUXA, T_CICLO, T_FALTA, T_REDE, T_ROMPE, T_SAI, T_FIM = 3.0, 4.6, 5.4, 9.0, 17.0, 20.5, 23.0, 23.8, 26.5

def x_ela(t):
    if t < T_PUXA: return 430 + 230 * sv(t / T_PUXA * 0.9)              # anda até perto da porta
    if t < T_CICLO: return 640 - 170 * sv((t - T_PUXA) / (T_CICLO - T_PUXA))   # puxada de volta
    if t < T_SAI: return 470
    return 470 + 320 * sv((t - T_SAI) / (T_FIM - T_SAI))

def texto(im, xy, s, f, cor, a):
    if a < 0.02: return im
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=f, fill=cor + (255,), anchor='ms')
    sh = lay.split()[3].filter(ImageFilter.GaussianBlur(8)); s2 = Image.new('RGBA', im.size, (0, 0, 0, 255)); s2.putalpha(sh)
    lay = Image.alpha_composite(s2, lay); lay.putalpha(lay.split()[3].point(lambda v: int(v * cl(a))))
    return Image.alpha_composite(im, lay)

fundo = Image.fromarray(np.clip(estilo.granulado(estilo.fundo()), 0, 255).astype(np.uint8)).convert('RGBA')

def quadro(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, 'RGBA')   # camada da cena
    cena = 1 - 0.55 * jan(t, T_CICLO, T_FALTA, 0.6)           # a cena recua enquanto o ciclo aparece
    d.line([(90, CHAO), (990, CHAO)], fill=C + (int(200 * cena),), width=4)
    # porta, com luz quando ela sai
    luz = ap(t, T_ROMPE, 1.2)
    if luz > 0.02:
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).rectangle((PORTA - 20, CHAO - 380, PORTA + 170, CHAO), fill=G + (int(110 * luz),))
        im = Image.alpha_composite(im, gl.filter(ImageFilter.GaussianBlur(40))); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle((PORTA, CHAO - 360, PORTA + 150, CHAO), outline=B + (int(230 * cena),), width=5,
                fill=(G + (int(70 * luz),)) if luz > 0.02 else None)
    d.ellipse((PORTA + 18, CHAO - 190, PORTA + 30, CHAO - 178), fill=G + (int(255 * cena),))
    # celular no chão à esquerda, acende com a notificação
    on = ap(t, T_NOTIF, 0.25) * (1 - ap(t, T_ROMPE, 0.5))
    cx, cy = CEL
    d.rounded_rectangle((cx - 34, cy - 60, cx + 34, cy + 60), radius=12, fill=(25, 24, 22, int(255 * cena)), outline=C + (int(255 * cena),), width=4)
    if on > 0.02:
        d.rounded_rectangle((cx - 26, cy - 50, cx + 26, cy + 50), radius=8, fill=(230, 220, 200, int(230 * on)))
        if t > T_NOTIF and t < T_CICLO + 0.5:   # balão da mensagem
            a = jan(t, T_NOTIF, T_CICLO + 0.5, 0.25)
            d.rounded_rectangle((cx - 20, cy - 190, cx + 290, cy - 100), radius=30, fill=(245, 242, 235, int(240 * a)))
            d.polygon([(cx + 10, cy - 102), (cx + 40, cy - 102), (cx + 6, cy - 70)], fill=(245, 242, 235, int(240 * a)))
            d.text((cx + 135, cy - 133), 'volta pra mim', font=estilo.sem_serifa(38, 600), fill=(30, 28, 25, int(255 * a)), anchor='ms')
    # fio dourado: do celular até ela, tenso, e rompe
    xe = x_ela(t)
    fio = ap(t, T_VIRA, 0.4) * (1 - ap(t, T_ROMPE, 0.2))
    if fio > 0.02:
        afrouxa = ap(t, T_REDE, 1.2)
        meio = ((cx + xe) / 2, CHAO - 150 + 120 * afrouxa)
        pts = [(cx + (xe - cx) * k / 20, (cy - 20) * (1 - k / 20) ** 2 + 2 * meio[1] * (k / 20) * (1 - k / 20) + (CHAO - 150) * (k / 20) ** 2) for k in range(21)]
        d.line(pts, fill=G + (int(255 * fio * cena),), width=int(6 - 3 * afrouxa), joint='curve')
    if T_ROMPE < t < T_ROMPE + 0.8:          # faíscas do rompimento
        p = (t - T_ROMPE) / 0.8
        for k in range(8):
            ang = k * math.pi / 4; rr = 20 + 70 * p
            mx = (cx + xe) / 2
            d.ellipse((mx + rr * math.cos(ang) - 5, CHAO - 120 + rr * math.sin(ang) - 5, mx + rr * math.cos(ang) + 5, CHAO - 120 + rr * math.sin(ang) + 5), fill=G + (int(255 * (1 - p)),))
    # rede de apoio: duas figuras chegam pela esquerda
    rede = ap(t, T_REDE, 0.8)
    if rede > 0.02:
        for k, x0 in enumerate((290, 380)):
            xr = x0 - 200 * (1 - rede)
            ela(d, xr, CHAO - 6, rede * cena * 0.9, braco=0.4 + 0.3 * ap(t, T_REDE + 0.6), lado=1, t=t + k, emo=dict(sorriso=0.6))
    # ela: anda, vira para o celular, é puxada, fica, sai
    andando = (t < T_PUXA - 0.3) or (T_SAI < t < T_FIM)
    bob = -6 * abs(math.sin(t * 7)) if andando else 0
    lado = -1 if T_VIRA < t < T_SAI else 1
    emo = dict(sorriso=0.2) if t < T_NOTIF else (dict(triste=0.7) if t < T_REDE else dict(sorriso=0.4 + 0.5 * ap(t, T_SAI)))
    ela(d, xe, CHAO - 6 + bob, cena, braco=0.15, lado=lado, cabeca_baixa=0.5 * jan(t, T_PUXA, T_REDE), t=t, emo=emo)
    # mala na mão
    mx = xe - lado * 40
    if t < T_FIM - 0.3:
        d.rounded_rectangle((mx - 30, CHAO - 120 + bob, mx + 30, CHAO - 70 + bob), radius=8, fill=(90, 70, 45, int(255 * cena)), outline=G + (int(255 * cena),), width=3)
        d.arc((mx - 14, CHAO - 136 + bob, mx + 14, CHAO - 112 + bob), 180, 360, fill=G + (int(255 * cena),), width=3)
    big = im.resize((int(W * K), int(H * K)), Image.BICUBIC)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cam.paste(big, (int(W / 2 - CENTRO[0] * K), int(TELA_Y - CENTRO[1] * K)))
    im = Image.alpha_composite(fundo.copy(), cam)
    # o ciclo, desenhado por cima
    ac = jan(t, T_CICLO, T_FALTA, 0.5)
    if ac > 0.02:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay, 'RGBA')
        prog = cl((t - T_CICLO) / 3.6)
        dl.arc((CX - R, CY - R, CX + R, CY + R), -90, -90 + 360 * prog, fill=G + (230,), width=5)
        nos = ['dor', 'alívio', 'promessa', 'volta']
        for k, nome in enumerate(nos):
            ang = -math.pi / 2 + k * math.pi / 2
            px, py = CX + R * math.cos(ang), CY + R * math.sin(ang)
            a = ap(t, T_CICLO + 0.9 * k, 0.4)
            if a < 0.02: continue
            dl.ellipse((px - 82, py - 46, px + 82, py + 46), fill=(14, 14, 14, int(235 * a)), outline=G + (int(255 * a),), width=3)
            dl.text((px, py + 14), nome, font=ebg('Medium', 42), fill=B + (int(255 * a),), anchor='ms')
        giro = (t - T_CICLO - 3.6) * 1.6
        if giro > 0:
            px, py = CX + R * math.cos(-math.pi / 2 + giro), CY + R * math.sin(-math.pi / 2 + giro)
            dl.ellipse((px - 12, py - 12, px + 12, py + 12), fill=G + (255,))
        lay.putalpha(lay.split()[3].point(lambda v: int(v * ac)))
        im = Image.alpha_composite(im, lay)
    # textos: cada cena com uma legenda que explica o que está acontecendo
    def bloco(im, t0, t1, linhas, y=360):
        a = jan(t, t0, t1, 0.4)
        for k, (s_, f, cor, atraso) in enumerate(linhas):
            im = texto(im, (W / 2, y + k * 92), s_, f, cor, a * ap(t, t0 + atraso, 0.4) if atraso else a)
        return im
    im = bloco(im, -1, T_NOTIF - 0.1, [('Eu sei que me faz mal,', ebg('Regular', 74), B, 0), ('mas eu sempre volto.', ebg('Regular', 74), B, 0)], 330)
    im = texto(im, (W / 2, 540), 'Por quê?', ebg('Italic', 104), G, 1 - ap(t, T_NOTIF - 0.5, 0.4))
    im = bloco(im, T_NOTIF, T_PUXA, [('Ela decide ir embora.', ebg('Regular', 70), B, 0), ('Mas chega uma mensagem...', ebg('Italic', 70), G, 0.8)])
    im = bloco(im, T_PUXA, T_CICLO, [('E algo puxa', ebg('Regular', 72), B, 0), ('ela de volta.', ebg('Italic', 76), G, 0.6)])
    im = bloco(im, T_CICLO, T_CICLO + 4.2, [('É sempre o mesmo ciclo:', ebg('Regular', 68), B, 0), ('dor, alívio, promessa... e volta.', ebg('Italic', 64), G, 1.0)])
    im = bloco(im, T_CICLO + 4.2, T_FALTA, [('Dor e carinho alternados', ebg('Regular', 66), B, 0), ('prendem mais do que só a dor.', ebg('Regular', 66), B, 0), ('Isso tem nome: vínculo traumático.', ebg('Italic', 58), G, 1.4)])
    im = bloco(im, T_FALTA, T_REDE, [('Sentir falta não prova', ebg('Regular', 70), B, 0), ('que era amor saudável.', ebg('Italic', 74), G, 0.6)])
    im = bloco(im, T_REDE, T_ROMPE, [('O primeiro passo', ebg('Regular', 72), B, 0), ('é enxergar.', ebg('Italic', 80), G, 0.6)])
    im = bloco(im, T_ROMPE, T_FIM, [('O resto vem', ebg('Regular', 72), B, 0), ('um passo de cada vez.', ebg('Italic', 74), G, 0.7)])
    a4 = ap(t, T_FIM, 0.4)
    im = texto(im, (W / 2, 360), '“Algumas coisas dependem de nós;', ebg('Italic', 60), B, a4)
    im = texto(im, (W / 2, 440), 'outras não.”', ebg('Italic', 60), B, a4)
    im = texto(im, (W / 2, 510), 'Epicteto, Manual, 1', ebg('Regular', 36), C, a4)
    im = texto(im, (W / 2, 610), 'Isto não é diagnóstico. Se dói, procure apoio.', ebg('Regular', 36), C, a4)
    estilo.texto_espacado(ImageDraw.Draw(im, 'RGBA'), (W / 2, 1720), 'SÉRIE AMOR & LIMITES · EP. 4   ·   @MENTE_MULHER_ESTOICA', estilo.sem_serifa(22, 500), (170, 165, 158, 210), 4)
    return im.convert('RGB')

if __name__ == '__main__':
    if capa: quadro(1.0).save(capa)
    ff = midia.gravador(saida.with_suffix('.mudo.mp4'), estatico=False)
    for k in range(int(T * FPS)):
        t = k / FPS
        ff.stdin.write(estilo.para_bytes(np.asarray(quadro(t), np.float32) * cl((T - t) / 0.4)))
    ff.stdin.close(); ff.wait(); midia.juntar_audio(saida.with_suffix('.mudo.mp4'), saida)
    saida.with_suffix('.mudo.mp4').unlink(missing_ok=True); print('ok', saida)
