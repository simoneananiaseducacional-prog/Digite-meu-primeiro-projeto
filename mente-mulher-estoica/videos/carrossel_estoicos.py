"""Carrossel 'O que os homens / as mulheres estoicos fazem' (2 imagens 4:5, preto, título serifado, última frase em dourado).
Uso: python3 carrossel_estoicos.py pasta_saida"""
import sys
sys.path.insert(0, '/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos')
import estilo
from PIL import Image, ImageDraw
from pathlib import Path
W, H, X = 1080, 1350, 80
BR, CREME, G = (236, 236, 236), (245, 238, 226), estilo.DOURADO
SLIDES = [
 ("O que os homens\nestoicos fazem",
  [["Agem sobre o que depende deles."],
   ["Quando são feridos, colocam limites", "sem buscar vingança."],
   ["Fazem o que é justo, mesmo quando", "ninguém está olhando."],
   ["Cumprem a palavra, inclusive", "quando isso custa conforto."],
   ["Cuidam de quem amam e respeitam", "a escolha de quem decide partir."]], None),
 ("O que as mulheres\nestoicas fazem",
  [["Sabem o que é delas e o que não é."],
   ["Quando são feridas, colocam limites", "sem pedir desculpas por isso."],
   ["Fazem o que é certo, mesmo quando", "ninguém aplaude."],
   ["Cumprem a palavra consigo mesmas,", "inclusive quando isso custa agradar."],
   ["Amam sem se perder e sabem partir", "quando o amor vira prisão."]],
  ["Quando os dois se encontram,", "ninguém controla e ninguém se anula."]),
]
def gerar(pasta):
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    ft, fc, fi, fa = estilo.serifa(96, 600), estilo.sem_serifa(40, 400), estilo.serifa_italica(50, 500), estilo.serifa_italica(44, 500)
    for n, (tit, blocos, fecho) in enumerate(SLIDES, 1):
        im = Image.new('RGB', (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
        y = 100
        for l in tit.split('\n'):
            d.text((X, y), l, font=ft, fill=CREME); y += 100
        y += 50
        for k, b in enumerate(blocos):
            ultimo = k == len(blocos) - 1
            for l in b:
                assert d.textlength(l, font=fc) < W - 2 * X, l
                d.text((X, y), l, font=fc, fill=G if ultimo else BR); y += 52
            y += 30
        if fecho:
            y += 10; d.line((X, y, X + 120, y), fill=G, width=2); y += 34
            for l in fecho:
                d.text((X, y), l, font=fi, fill=G); y += 58
        d.text((X, H - 110), '@mente_mulher_estoica', font=fa, fill=BR)
        assert y < H - 130, (n, y)
        im.save(pasta / f'estoicos_{n}.png')
    print('ok', pasta)
if __name__ == '__main__': gerar(sys.argv[1])
