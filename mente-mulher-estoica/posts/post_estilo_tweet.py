"""Post estilo tweet com o design da marca (aprendizado 060, versão clara escolhida pela Simone).
Uso: python3 post_estilo_tweet.py foto.jpg pasta_saida
"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/917900966315/scratchpad')
from PIL import Image, ImageDraw, ImageOps
import importlib.util
spec=importlib.util.spec_from_file_location('r','/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/posts/carrossel_escolhas.py')
sys.argv=[sys.argv[0]]+sys.argv[1:3]
src=open('/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/posts/carrossel_escolhas.py').read().split('# 1 capa')[0]
g={}; exec(src,g)
W,H=1080,1920
OFF,PRETO,OURO,VINHO,TINTA,CINZA=g['OFF'],g['PRETO'],g['OURO'],g['VINHO'],g['TINTA'],g['CINZA']
SB,SBI,SM,MB,MX,MS=g['SB'],g['SBI'],g['SM'],g['MB'],g['MX'],g['MS']
def build(fundo,texto,sub,acento,nome):
    im=Image.new('RGB',(W,H),fundo)
    n=Image.effect_noise((W,H),12).convert('L'); im=Image.blend(im,ImageOps.colorize(n,(0,0,0),(255,255,255)),0.03)
    d=ImageDraw.Draw(im); X=90
    y=470
    av=ImageOps.fit(Image.open(g['FOTO']),(176,176),centering=(0.55,0.28))
    mk=Image.new('L',(176,176),0); ImageDraw.Draw(mk).ellipse((0,0,175,175),fill=255)
    d.ellipse((X-8,y-8,X+184,y+184),outline=OURO,width=4); im.paste(av,(X,y),mk)
    d.text((X+220,y+60),'Mente Mulher Estoica',font=SB(56),fill=texto,anchor='lm')
    d.text((X+220,y+122),'@mente_mulher_estoica  ·  agora',font=MS(30),fill=sub,anchor='lm')
    y+=250
    d.text((X,y),'Estoicismo não é frieza.',font=SB(82),fill=texto); y+=96
    d.text((X,y),'É escolher, todos os dias:',font=SBI(78),fill=acento); y+=140
    d.line((X,y-40,X+110,y-40),fill=OURO,width=3)
    for t in ['Pausa antes de reagir.','Limites sem culpa.','Coerência.','Humildade para rever.','Gratidão.','Responsabilidade pelo que faz.']:
        g['estrela'](d,X+12,y+33,12,OURO); d.text((X+48,y),t,font=MX(49),fill=texto); y+=90
    d.text((W//2,H-150),'M E N T E   M U L H E R   E S T O I C A',font=SM(28),fill=sub,anchor='mm')
    im.save(g['out']+f'{nome}.png')
build(OFF,TINTA,(110,100,90),VINHO,'tweet_marca_claro')
build(PRETO,OFF,CINZA,OURO,'tweet_marca_escuro')
