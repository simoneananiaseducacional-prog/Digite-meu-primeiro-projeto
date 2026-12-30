"""Carrossel "Por que ela ainda pede permissão?" (par do reel "Ela só pintou o cabelo", 13/12/2026).
Fundo claro e personagem colorida, no mesmo visual do reel. Fatores associados (não determinantes) com fonte em cada card.
Uso: python3 carrossel_por_que_pede_permissao.py pasta_saida
"""
import sys
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from reel_so_pintou_o_cabelo_cor import mae, espelho, FUNDO, TINTA, OURO, VINHO
from PIL import Image, ImageDraw
from pathlib import Path

W, H, X = 1080, 1350, 110
CARDS = [
    ('Amor condicional', 'Quando o carinho só vem se a criança agrada ou obedece, a autoestima passa a depender da aprovação dos outros.', 'Haines & Schutte, 2022 (meta-análise)'),
    ('Controle pela culpa', '"Depois de tudo que eu fiz por você." Esse tipo de controle está associado a mais insegurança no amor e, anos depois, a ciúme e controle no namoro.', 'Choe et al., 2020 (estudo longitudinal)'),
    ('Parte vem do temperamento', 'Estudos com gêmeos indicam que cerca de um terço da forma como nos vinculamos está ligada ao temperamento herdado. O resto vem da história de cada um.', 'Dugan et al., 2025 (1.377 gêmeos)'),
    ('A gente aprende olhando', 'A criança observa como os adultos se relacionam e tende a repetir: quem pede permissão, quem decide, quem se cala.', 'Bandura, Teoria da Aprendizagem Social, 1977'),
    ('O ciclo passa adiante', 'O padrão de controle tende a se repetir entre gerações: da avó para a mãe, da mãe para a filha.', 'Otterpohl et al., 2019'),
    ('Escravidão emocional', 'Sentir-se responsável pelo que o outro sente. Por isso desagradar parece tão perigoso.', 'Marshall Rosenberg, Comunicação Não Violenta'),
    ('A boa notícia', 'Experiências da vida adulta podem mudar esse padrão de forma duradoura. A infância explica, mas não decide.', 'Fraley et al., 2021 (estudo longitudinal)'),
]
N = len(CARDS) + 2

def base(i):
    im = Image.new('RGBA', (W, H), FUNDO + (255,)); d = ImageDraw.Draw(im)
    f = estilo.sem_serifa(28, 600); s = f'{i}/{N}'; d.text((W - X - d.textlength(s, font=f), 70), s, font=f, fill=OURO)
    estilo.texto_espacado(d, (W / 2, H - 70), '@MENTE_MULHER_ESTOICA', estilo.sem_serifa(24, 500), (120, 105, 95), 6)
    return im, d

def linhas(d, texto, y, f, cor, larg=W - 2 * X, entre=1.35, desenhar=True):
    fn = estilo.sem_serifa(int(f.size * 0.76), 500)        # números em Montserrat
    def fo(p): return fn if any(c.isdigit() for c in p) else f
    esp = d.textlength(' ', font=f)
    for l in estilo.quebrar_linhas(texto, f, larg):
        ps = l.split(' '); w = sum(d.textlength(q, font=fo(q)) for q in ps) + esp * (len(ps) - 1); x = (W - w) / 2
        if desenhar:
            for q in ps:
                d.text((x, y + (f.size * 0.15 if fo(q) is fn else 0)), q, font=fo(q), fill=cor); x += d.textlength(q, font=fo(q)) + esp
        y += f.size * entre
    return y

def figura(im, emo, braco, lado, baixa, y0, esc=1.15):
    sub = Image.new('RGBA', (675, 1200), (0, 0, 0, 0)); ds = ImageDraw.Draw(sub, 'RGBA')
    espelho(ds); ds.ellipse((90, 870, 560, 915), fill=(0, 0, 0, 30))
    mae(ds, 300, 900, emo, braco=braco, lado=lado, baixa=baixa)
    sub = sub.crop((20, 440, 655, 930)).resize((int(635 * esc), int(490 * esc)), Image.LANCZOS)
    im.alpha_composite(sub, ((W - sub.width) // 2, y0))

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
# capa
im, d = base(1)
y = linhas(d, 'Ela tem mais de 50 anos', 150, estilo.serifa(78, 500), TINTA)
y = linhas(d, 'e ainda pede permissão.', y, estilo.serifa(78, 500), TINTA)
linhas(d, 'Por quê?', y + 20, estilo.serifa_italica(84, 600), VINHO)
figura(im, {'triste': 0.5}, 0.0, -1, 0.8, 560, 1.45)
im.convert('RGB').save(out / '01.png')
# cards
for k, (tit, txt, fonte) in enumerate(CARDS, start=2):
    im, d = base(k)
    f = estilo.sem_serifa(30, 600); s = f'{k - 1:02d}'; d.text((X, 170), s, font=f, fill=OURO)
    ft, fb = estilo.serifa(84, 600), estilo.serifa(60, 500)
    alt = linhas(d, tit, 0, ft, VINHO, desenhar=False) + 100 + linhas(d, txt, 0, fb, TINTA, desenhar=False)
    y = linhas(d, tit, (H - alt) / 2 - 40, ft, VINHO)
    d.line([(W / 2 - 60, y + 30), (W / 2 + 60, y + 30)], fill=OURO, width=4)
    y = linhas(d, txt, y + 90, fb, TINTA)
    linhas(d, fonte, 1130, estilo.serifa_italica(38, 500), OURO)
    im.convert('RGB').save(out / f'{k:02d}.png')
# final
im, d = base(N)
y = linhas(d, 'Parte vem do temperamento.', 150, estilo.serifa(60, 500), TINTA)
y = linhas(d, 'Parte vem da história.', y, estilo.serifa(60, 500), TINTA)
y = linhas(d, 'Nenhuma das duas decide sozinha.', y + 10, estilo.serifa_italica(62, 600), VINHO)
figura(im, {'sorriso': 1}, 0.9, -1, 0.0, 520, 1.1)
linhas(d, 'Qual desses você reconheceu? Manda para quem precisa entender.', 1100, estilo.serifa(46, 600), TINTA, entre=1.3)
im.convert('RGB').save(out / f'{N:02d}.png')
print('ok', out)
