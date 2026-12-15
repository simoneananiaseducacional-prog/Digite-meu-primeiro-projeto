"""Reel curto de foto com frase (zoom lento + texto no céu) e a imagem estática para story/post.
Uso: python3 reel_foto_frase.py foto.jpg saida.mp4 imagem.jpg
A foto é pessoal da Simone: nunca commitar a foto nem o vídeo gerado.
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from midia import gravador
from estilo import LARGURA as W, ALTURA as H, FPS
import estilo
F='/home/user/Digite-meu-primeiro-projeto/mente-mulher-estoica/videos/fontes/'
def fv(n,s,v):
    f=ImageFont.truetype(F+n,s); f.set_variation_by_name(v); return f
SERIF=lambda s:fv('CormorantGaramond.ttf',s,'SemiBold'); ITAL=lambda s:fv('CormorantGaramond-Italic.ttf',s,'SemiBold Italic')
MONT=lambda s:fv('Montserrat.ttf',s,'SemiBold')
OFF=(248,243,232); OURO=(240,200,120)
foto,saida,imagem=sys.argv[1:4]
base=Image.open(foto).convert('RGB')
esc=max(W/base.width,H/base.height)*1.14
base=base.resize((int(base.width*esc),int(base.height*esc)),Image.LANCZOS)
DUR=17.0; N=int(DUR*FPS)
def quadro_foto(t):
    z=1+0.10*(t/DUR)
    w,h=int(W*1.0/1.14*esc/esc*base.width/W*W/ base.width*1.14/z*1.0),0
    cw,ch=int(base.width/z),int(base.height/z)
    cx=base.width/2+ (base.width*0.04)*(t/DUR); cy=base.height*0.48
    box=(int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))
    return base.crop(box).resize((W,H),Image.BILINEAR)
def sombra_topo(im):
    g=Image.linear_gradient('L').rotate(180).resize((W,int(H*0.55)))
    camada=Image.new('RGB',(W,int(H*0.55)),(5,10,25))
    im.paste(camada,(0,0),g.point(lambda v:int(v*0.45)))
    return im
def texto(d,y,linhas,font,cor,a,lh=1.14):
    c=tuple(int(v) for v in cor)+(int(255*a),)
    for l in linhas:
        d.text((W//2,y),l,font=font,fill=c,anchor='ma'); y+=int(font.size*lh)
    return y
def fade(t,a,b,f=0.6):
    if t<a or t>b: return 0
    return max(0,min(1,(t-a)/f if a>0 else 1,(b-t)/f))
L1=['Há uma imensidão','de possibilidades']
L2=['além daquilo que','insistimos em controlar.']
def desenhar(t,final=False):
    im=sombra_topo(quadro_foto(t)); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    a1=1 if final else fade(t,0,10.2); a2=1 if final else fade(t,3.2,10.2)
    if a1:
        y=texto(d,380,L1,SERIF(96),OFF,a1)
        texto(d,y+10,L2,ITAL(92),OURO,a2 if not final else 1)
    a3=0 if final else fade(t,10.8,DUR+1)
    if a3:
        y=texto(d,400,['Algumas coisas','dependem de nós.'],SERIF(96),OFF,a3)
        y=texto(d,y+10,['Outras não.'],ITAL(96),OURO,a3)
        texto(d,y+40,['EPICTETO, MANUAL, 1'],MONT(30),OFF,a3*0.9)
    ov.alpha_composite(MARCA)
    sh=ov.filter(ImageFilter.GaussianBlur(6)); sd=Image.new('RGBA',(W,H),(0,0,0,0)); sd.putalpha(sh.split()[3].point(lambda v:int(v*0.55)))
    im=im.convert('RGBA'); im.alpha_composite(sd); im.alpha_composite(ov)
    return im.convert('RGB')
MARCA=estilo.moldura()
_d=ImageDraw.Draw(MARCA); _d.rectangle((0,estilo.BASE_SEGURA+10,W,estilo.BASE_SEGURA+70),fill=(0,0,0,0))
_d.text((W//2,estilo.BASE_SEGURA+40),'@mente_mulher_estoica',font=MONT(34),fill=OFF+(240,),anchor='mm')
p=gravador(saida,estatico=False)
for i in range(N): p.stdin.write(desenhar(i/FPS).tobytes())
p.stdin.close(); p.wait()
desenhar(0,final=True).save(imagem,quality=95)
